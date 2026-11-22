/* ScummVM - Graphic Adventure Engine
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "base/plugins.h"
#include "common/archive.h"
#include "common/config-manager.h"
#include "director/director.h"
#include "engines/advancedDetector.h"
#include "safecracker/cdarchive.h"

#if !PLUGIN_ENABLED_STATIC(DIRECTOR) || !PLUGIN_ENABLED_STATIC(SAFECRACKER)
#error Safecracker requires a static ScummVM build with Director enabled.
#endif

namespace Safecracker {

class SafecrackerEngine final : public Director::DirectorEngine {
public:
	SafecrackerEngine(OSystem *system, const Director::DirectorGameDescription *description, Common::Archive *cd)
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
	Director::DirectorGameDescription _runtimeDescription;
	Common::ScopedPtr<Common::Archive> _cd;
};

class MetaEngine final : public AdvancedMetaEngine<Director::DirectorGameDescription> {
public:
	const char *getName() const override { return "safecracker"; }

	Common::Error createInstance(OSystem *system, Engine **engine,
	                             const Director::DirectorGameDescription *description) const override {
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

REGISTER_PLUGIN_STATIC(SAFECRACKER, PLUGIN_TYPE_ENGINE, Safecracker::MetaEngine);
