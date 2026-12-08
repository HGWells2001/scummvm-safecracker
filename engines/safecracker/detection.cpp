/* ScummVM - Graphic Adventure Engine
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "base/plugins.h"
#include "director/director.h"
#include "engines/advancedDetector.h"
#include "safecracker/cdarchive.h"

namespace Safecracker {

static const PlainGameDescriptor games[] = {
	{"safecracker", "Safecracker (1997)"},
	{nullptr, nullptr}
};

static const Director::DirectorGameDescription gameDescriptions[] = {
	{
		{
			"safecracker", "",
			AD_ENTRY3s(kCDInstaller, "b563c3197ccab9076c9e0419bb37de03", kCDInstallerSize,
			           "MEDIA/SHARED.CXT", "15cb346b16217fb32a44f2adc032782d", 215738,
			           "MEDIA/R00/R00.MOV", "b332f53cef35803504512560c2119da6", 9798896),
			Common::EN_ANY, Common::kPlatformWindows,
			ADGF_UNSTABLE | Director::GF_TRUECOLOR, GUIO1(GUIO_NOASPECT)
		},
		Director::GID_GENERIC, 501
	},
	{
		{
			"safecracker", "",
			AD_ENTRY2s("sc_eng.exe", "t:01871e94a5d9b0fad2b063b486cda3f1", 1415977,
			           "SC_DATA/Main_eng.dxr", "ecc8f8b40956ad36041b5492ec5a4577", 6491010),
			Common::EN_ANY, Common::kPlatformWindows,
			ADGF_UNSTABLE | Director::GF_TRUECOLOR, GUIO1(GUIO_NOASPECT)
		},
		Director::GID_GENERIC, 501
	},
	{ AD_TABLE_END_MARKER, Director::GID_GENERIC, 0 }
};

static const DebugChannelDef debugChannels[] = {
	{Director::kDebugLoading, "loading", "Director resource loading"},
	{Director::kDebugEvents, "events", "Director event and frame processing"},
	{Director::kDebugCompile, "compile", "Lingo script loading and compilation"},
	{Director::kDebugLingoExec, "lingoexec", "Lingo script execution"},
	{Director::kDebugLingoThe, "lingothe", "Lingo property access"},
	{Director::kDebugImages, "images", "Image and video rendering"},
	{Director::kDebugSound, "sound", "Director sound playback"},
	{Director::kDebugFewFramesOnly, "fewframesonly", "Run only the first frames"},
	DEBUG_CHANNEL_END
};

class MetaEngineDetection final : public AdvancedMetaEngineDetection<Director::DirectorGameDescription> {
public:
	MetaEngineDetection() : AdvancedMetaEngineDetection(gameDescriptions, games) {
		_flags = kADFlagMatchFullPaths;
		_maxScanDepth = 3;
	}

	const char *getName() const override { return "safecracker"; }
	const char *getEngineName() const override { return "Safecracker"; }
	const char *getOriginalCopyright() const override { return "Safecracker (C) 1997 Daydream Software"; }
	const DebugChannelDef *getDebugChannels() const override { return debugChannels; }
};

} // namespace Safecracker

REGISTER_PLUGIN_STATIC(SAFECRACKER_DETECTION, PLUGIN_TYPE_ENGINE_DETECTION, Safecracker::MetaEngineDetection);
