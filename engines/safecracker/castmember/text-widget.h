/* ScummVM - Graphic Adventure Engine
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef SAFECRACKER_TEXT_WIDGET_H
#define SAFECRACKER_TEXT_WIDGET_H

#include "graphics/macgui/mactext.h"

namespace Safecracker {

class TextWidget final : public Graphics::MacText {
public:
	using Graphics::MacText::MacText;

	int getLineTop(int line) { return _canvas._text[line].y + calculateOffset().y; }
	int getScrollPos() const { return _scrollPos; }

	void setScrollPos(int position) {
		if (!_fixedDims)
			return;

		const int cursorStep = 12;
		const int visibleHeight = isEditable() ? cursorStep : getDimensions().height();
		const int newPosition = CLIP(position, 0, MAX(0, getTextHeight() - visibleHeight));
		const int oldPosition = _scrollPos;
		_scrollPos = newPosition;
		undrawCursor();
		_cursorY -= newPosition - oldPosition;
		setDirty(true);
	}
};

} // namespace Safecracker

#endif
