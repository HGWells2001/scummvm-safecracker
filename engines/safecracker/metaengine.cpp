/* ScummVM - Graphic Adventure Engine
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "base/plugins.h"
#include "common/archive.h"
#include "common/config-manager.h"
#include "safecracker/director.h"
#include "engines/advancedDetector.h"
#include "safecracker/cdarchive.h"

namespace Safecracker {

DirectorGameGID DirectorEngine::getGameGID() const {
	return _gameDescription->gameGID;
}

const char *DirectorEngine::getGameId() const {
	return _gameDescription->desc.gameId;
}

Common::Platform DirectorEngine::getPlatform() const {
	return _gameDescription->desc.platform;
}

uint32 DirectorEngine::getGameFlags() const {
	return _gameDescription->desc.flags;
}

bool DirectorEngine::isDemo() const {
	return (bool)(_gameDescription->desc.flags & ADGF_DEMO);
}

uint16 DirectorEngine::getDescriptionVersion() const {
	return _gameDescription->version;
}

Common::Language DirectorEngine::getLanguage() const {
	return _gameDescription->desc.language;
}

const char *DirectorEngine::getExtra() {
	return _gameDescription->desc.extra;
}

bool DirectorEngine::hasFeature(EngineFeature f) const {
	return false;
		//(f == kSupportsReturnToLauncher);
}

class SafecrackerEngine final : public DirectorEngine {
public:
	SafecrackerEngine(OSystem *system, const DirectorGameDescription *description, Common::Archive *cd)
		: DirectorEngine(system, description), _runtimeDescription(*description), _cd(cd) {}

protected:
	Common::Error run() override {
		if (!_cd)
			return DirectorEngine::run();

		const char *archiveId = "safecracker-cd-installer";
		SearchMan.add(archiveId, _cd.get(), 1, false);
		const auto *originalDescription = _gameDescription;
		_runtimeDescription.desc.filesDescriptions[0].fileName = kProjector;
		_gameDescription = &_runtimeDescription;
		Common::Error result = DirectorEngine::run();
		_gameDescription = originalDescription;
		SearchMan.remove(archiveId);
		return result;
	}

private:
	DirectorGameDescription _runtimeDescription;
	Common::ScopedPtr<Common::Archive> _cd;
};

class MetaEngine final : public AdvancedMetaEngine<DirectorGameDescription> {
public:
	const char *getName() const override { return "safecracker"; }

	Common::Error createInstance(OSystem *system, Engine **engine,
	                             const DirectorGameDescription *description) const override {
		Common::Archive *cd = nullptr;
		if (Common::String(description->desc.filesDescriptions[0].fileName).equalsIgnoreCase(kCDInstaller)) {
			Common::String error;
			cd = openCDArchive(ConfMan.getPath("path"), error);
			if (!cd)
				return Common::Error(Common::kNoGameDataFoundError, error);
		}
		*engine = new SafecrackerEngine(system, description, cd);
		return Common::kNoError;
	}
};

} // namespace Safecracker

#if PLUGIN_ENABLED_DYNAMIC(SAFECRACKER)
REGISTER_PLUGIN_DYNAMIC(SAFECRACKER, PLUGIN_TYPE_ENGINE, Safecracker::MetaEngine);
#else
REGISTER_PLUGIN_STATIC(SAFECRACKER, PLUGIN_TYPE_ENGINE, Safecracker::MetaEngine);
#endif
