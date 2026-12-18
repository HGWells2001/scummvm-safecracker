/* ScummVM - Graphic Adventure Engine
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "common/events.h"
#include "common/system.h"
#include "safecracker/director.h"
#include "safecracker/cast.h"
#include "safecracker/archive.h"
#include "safecracker/castmember/castmember.h"
#include "safecracker/channel.h"
#include "safecracker/lingo/lingo.h"
#include "safecracker/lingo/lingo-the.h"
#include "safecracker/movie.h"
#include "safecracker/score.h"
#include "safecracker/sprite.h"
#include "safecracker/window.h"

namespace Safecracker {

Score::PuzzleCheat Score::getPuzzleCheat() {
	const Common::String movie = _movie->getArchive()->getPathName().baseName();
	if (movie.equalsIgnoreCase("MAIN_ENG.DXR")) {
		Common::String label = "PADLOCK";
		const uint16 padlock = getLabel(label);
		if (padlock && padlock == getCurrentLabelNumber() && _curFrameNumber <= padlock + 1u && _channels.size() > 13)
			return PuzzleCheat::Padlock;
	}
	if (movie.equalsIgnoreCase("PANEL.DXR") && _curFrameNumber == 7)
		return PuzzleCheat::FrontPanel;
	if ((movie.equalsIgnoreCase("PANELFL1.DXR") || movie.equalsIgnoreCase("PANELFL2.DXR")) && _curFrameNumber == 7)
		return PuzzleCheat::ElevatorPanel;
	if (movie.equalsIgnoreCase("PASCAL.DXR") && _curFrameNumber >= 3 && _channels.size() > 9 &&
			!_lingo->_globalvars.getValOrDefault("gCrackedList").asString().contains("PASCAL"))
		return PuzzleCheat::Pascal;
	if (movie.equalsIgnoreCase("KEYDISP.DXR") && _curFrameNumber == 4 && _channels.size() > 8)
		return PuzzleCheat::KeyDispenser;
	return PuzzleCheat::None;
}

bool Score::handlePuzzleCheatKey(const Common::Event &event) {
	if (scumm_stricmp(_vm->getGameId(), "safecracker") != 0)
		return false;
	if (event.type == Common::EVENT_KEYUP) {
		const bool handled = _puzzleCheatKeyHeld;
		_puzzleCheatKeyHeld = false;
		return handled;
	}
	if ((event.kbd.flags & Common::KBD_NON_STICKY) != (Common::KBD_CTRL | Common::KBD_SHIFT))
		return false;
	if (event.kbdRepeat)
		return true;
	_puzzleCheatKeyHeld = true;

	if (_puzzleCheat != PuzzleCheat::None) {
		_puzzleCheat = PuzzleCheat::None;
		g_system->displayMessageOnOSD(Common::U32String("Puzzle cheat cancelled"));
		return true;
	}

	_puzzleCheat = getPuzzleCheat();
	_puzzleCheatLastInput = g_system->getMillis();
	_puzzleCheatClicks = 0;
	g_system->displayMessageOnOSD(Common::U32String(_puzzleCheat == PuzzleCheat::None ?
			"No puzzle cheat available in this scene" : "Puzzle cheat activated"));
	return true;
}

uint Score::findPuzzleCheatMember(uint member) const {
	for (uint ch = 1; ch < _channels.size(); ++ch) {
		const Sprite *sprite = _channels[ch]->_sprite;
		if (sprite && sprite->_cast && sprite->_castId.castLib == 1 && sprite->_castId.member == (int)member)
			return ch;
	}
	return 0;
}

bool Score::clickPuzzleCheatChannel(uint channel) {
	if (!channel || channel >= _channels.size() || !_channels[channel]->_sprite)
		return false;
	Common::Rect bounds = _channels[channel]->getBbox();
	bounds.clip(_window->getSurface()->getBounds());
	const auto clickable = [this, channel](Common::Point point) {
		return getMouseSpriteIDFromPos(point) == channel && getActiveSpriteIDFromPos(point) == channel;
	};
	Common::Point point((bounds.left + bounds.right) / 2, (bounds.top + bounds.bottom) / 2);
	bool found = !bounds.isEmpty() && clickable(point);
	for (int y = bounds.top; y < bounds.bottom && !found; ++y) {
		for (int x = bounds.left; x < bounds.right && !found; ++x) {
			point = Common::Point(x, y);
			found = clickable(point);
		}
	}
	if (!found)
		return false;

	// Use the original controls so Lingo owns progression, animations and rewards.
	Common::Event event;
	event.mouse = point;
	auto *events = g_system->getEventManager();
	event.type = Common::EVENT_MOUSEMOVE;
	events->pushEvent(event);
	event.type = Common::EVENT_LBUTTONDOWN;
	events->pushEvent(event);
	event.type = Common::EVENT_LBUTTONUP;
	events->pushEvent(event);
	return true;
}

void Score::runPuzzleCheat() {
	if (_playState != kPlayStarted || _puzzleCheat != getPuzzleCheat()) {
		_puzzleCheat = PuzzleCheat::None;
		return;
	}

	const uint32 now = g_system->getMillis();
	const uint32 idle = now - _puzzleCheatLastInput;
	if (idle >= 10000 || _puzzleCheatClicks >= 70) {
		_puzzleCheat = PuzzleCheat::None;
		g_system->displayMessageOnOSD(Common::U32String("Puzzle cheat stopped"));
		return;
	}
	// Leave time for the original controls to handle and display each click.
	if (idle < 600)
		return;

	uint channel = 0;
	uint member = 0;
	bool submit = false;
	switch (_puzzleCheat) {
	case PuzzleCheat::Padlock:
		for (uint i = 11; i <= 13 && !channel; ++i)
			if (_channels[i]->_movieTime != 25)
				channel = i;
		if (!channel)
			_puzzleCheat = PuzzleCheat::None;
		break;
	case PuzzleCheat::FrontPanel:
	case PuzzleCheat::ElevatorPanel: {
		static const int front[] = {1, 9, 2, 3};
		static const int elevator[] = {1, 8, 1, 2};
		const int *solution = _puzzleCheat == PuzzleCheat::FrontPanel ? front : elevator;
		const int length = ARRAYSIZE(front);
		const auto &entered = _lingo->_globalvars.getValOrDefault("combinationList");
		const int count = _lingo->_globalvars.getValOrDefault("gCounter").asInt() - 1;
		if (entered.type != ARRAY || entered.u.farr->arr.size() != (uint)length || count < 0 || count > length)
			break;
		member = count == length ? 13 : solution[count] + 2;
		for (int i = 0; i < count; ++i)
			if (entered.u.farr->arr[i].asInt() != solution[i])
				member = 12; // Original clear button
		submit = member == 13;
		break;
	}
	case PuzzleCheat::Pascal: {
		static const int digits[] = {71, 70, 70, 75, 74, 74, 78};
		if (!_channels[3]->_sprite->_puppet) {
			member = 136;
			break;
		}
		for (uint i = 0; i < ARRAYSIZE(digits) && !channel; ++i)
			if (_channels[i + 3]->_sprite->_castId.member != digits[i])
				channel = i + 3;
		if (!channel) {
			member = 137;
			submit = true;
		}
		break;
	}
	case PuzzleCheat::KeyDispenser: {
		static const char *const letters[] = {"state14", "state15", "state4", "state13"};
		for (uint i = 0; i < ARRAYSIZE(letters); ++i) {
			auto *cast = _channels[i + 5]->_sprite->_cast;
			if (!cast)
				return;
			if (cast->getField(kTheName).asString() != letters[i]) {
				member = 28 + i;
				break;
			}
		}
		if (!member)
			_puzzleCheat = PuzzleCheat::None;
		break;
	}
	case PuzzleCheat::None:
		break;
	}
	if (member)
		channel = findPuzzleCheatMember(member);
	if (clickPuzzleCheatChannel(channel)) {
		_puzzleCheatLastInput = now;
		++_puzzleCheatClicks;
		if (submit)
			_puzzleCheat = PuzzleCheat::None;
	}
}

} // namespace Safecracker
