/* ScummVM - Graphic Adventure Engine
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "base/plugins.h"
#include "director/director.h"
#include "engines/advancedDetector.h"

#if !PLUGIN_ENABLED_STATIC(DIRECTOR) || !PLUGIN_ENABLED_STATIC(SAFECRACKER)
#error Safecracker requires a static ScummVM build with Director enabled.
#endif

namespace Safecracker {

class SafecrackerEngine final : public Director::DirectorEngine {
public:
	SafecrackerEngine(OSystem *system, const Director::DirectorGameDescription *description)
		: DirectorEngine(system, description) {}
};

class MetaEngine final : public AdvancedMetaEngine<Director::DirectorGameDescription> {
public:
	const char *getName() const override { return "safecracker"; }

	Common::Error createInstance(OSystem *system, Engine **engine,
	                             const Director::DirectorGameDescription *description) const override {
		*engine = new SafecrackerEngine(system, description);
		return Common::kNoError;
	}
};

} // namespace Safecracker

REGISTER_PLUGIN_STATIC(SAFECRACKER, PLUGIN_TYPE_ENGINE, Safecracker::MetaEngine);
