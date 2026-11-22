/* ScummVM - Graphic Adventure Engine
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef SAFECRACKER_CDARCHIVE_H
#define SAFECRACKER_CDARCHIVE_H

#include "common/scummsys.h"

namespace Common {
class Archive;
class Path;
class String;
}

namespace Safecracker {

constexpr char kCDInstaller[] = "sc32inst.exe";
constexpr uint32 kCDInstallerSize = 8542183;
constexpr char kProjector[] = "sc_eng.exe";

Common::Archive *openCDArchive(const Common::Path &path, Common::String &error);

}
#endif
