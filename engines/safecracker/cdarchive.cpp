/* ScummVM - Graphic Adventure Engine
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "safecracker/cdarchive.h"

#include "common/archive.h"
#include "common/array.h"
#include "common/compression/deflate.h"
#include "common/crc.h"
#include "common/endian.h"
#include "common/fs.h"
#include "common/ptr.h"
#include "common/stream.h"

namespace Safecracker {

// Catalog offsets and checksums for the English retail Windows CD.
static const struct {
	const char *path;
	uint32 record;
	uint32 size;
	uint32 crc;
} kFiles[] = {
	{kProjector,              0x6392f, 1415977, 0xb4fb3209},
	{"SC_DATA/Main_eng.cxt",  0x64885, 4837770, 0x8662b408},
	{"SC_DATA/Main_eng.dxr",  0x6495c, 6491010, 0x60b14d2c},
	{"Xtras/DSOUND_R.X32",    0x64224,   52224, 0xcf272f38},
	{"Xtras/FILEIO.X32",      0x642f9,   72192, 0x7b22e5c5},
	{"Xtras/KEYPOLL.X32",     0x643cf,   85504, 0x6b712ce7},
	{"Xtras/POMLITE.X32",     0x644a5,  212480, 0x9d585be5},
	{"Xtras/QTVRW32.X32",     0x6457b,  116224, 0x72fae92c},
	{"Xtras/svcoi.x32",       0x6464f,   97280, 0xf19ef09a},
	{"Xtras/Timextra.x32",    0x64726,   67584, 0x76ba5e88}
};

class CDArchive final : public Common::MemcachingCaseInsensitiveArchive {
public:
	bool load(Common::SeekableReadStream &installer, Common::String &error);

	bool hasFile(const Common::Path &path) const override {
		return _files.contains(path.normalize());
	}

	int listMembers(Common::ArchiveMemberList &members) const override {
		for (const auto &file : _files)
			members.push_back(Common::ArchiveMemberPtr(new Common::GenericArchiveMember(file._key, *this)));
		return _files.size();
	}

	const Common::ArchiveMemberPtr getMember(const Common::Path &path) const override {
		auto file = _files.find(path.normalize());
		if (file == _files.end())
			return Common::ArchiveMemberPtr();
		return Common::ArchiveMemberPtr(new Common::GenericArchiveMember(file->_key, *this));
	}

	Common::SharedArchiveContents readContentsForPath(const Common::Path &path) const override {
		auto file = _files.find(path);
		return file == _files.end() ? Common::SharedArchiveContents() : file->_value;
	}

private:
	Common::HashMap<Common::Path, Common::SharedArchiveContents,
	                Common::Path::IgnoreCase_Hash, Common::Path::IgnoreCase_EqualTo> _files;
};

bool CDArchive::load(Common::SeekableReadStream &installer, Common::String &error) {
	const uint32 footer = kCDInstallerSize - 8;
	const uint32 magic = MKTAG('E', 'S', 'I', 'V');
	error = "Invalid Safecracker Windows CD installer.";
	if (installer.size() != kCDInstallerSize || !installer.seek(footer) || installer.readUint32BE() != magic)
		return false;

	const uint32 segment = installer.readUint32LE();
	if (segment > footer - 16 || !installer.seek(segment) || installer.readUint32BE() != magic)
		return false;

	Common::CRC32 crc;
	for (const auto &file : kFiles) {
		error = Common::String::format("Cannot extract %s from the Safecracker CD installer.", file.path);
		if (!installer.seek(file.record) || installer.readUint32LE() != file.size)
			return false;
		const uint32 packedSize = installer.readUint32LE();
		const uint32 segmentNumber = installer.readUint32LE();
		const uint32 offset = installer.readUint32LE();
		if (segmentNumber != 1 || offset < 16 || offset > footer - segment ||
		    !packedSize || packedSize > footer - segment - offset)
			return false;

		// Installer VISE stores raw DEFLATE with each pair of bytes reversed.
		Common::Array<byte> packed;
		packed.resize(packedSize + (packedSize & 1), 0);
		if (!installer.seek(segment + offset) || installer.read(packed.data(), packedSize) != packedSize)
			return false;
		for (uint i = 0; i < packed.size(); i += 2)
			SWAP(packed[i], packed[i + 1]);

		byte *decoded = new byte[file.size];
		uint size = file.size;
		if (!Common::inflateZlibHeaderless(decoded, &size, packed.data(), packed.size()) ||
		    size != file.size || crc.crcFast(decoded, size) != file.crc) {
			delete[] decoded;
			return false;
		}
		_files[Common::Path(file.path)] = Common::SharedArchiveContents(decoded, size);
	}
	error.clear();
	return true;
}

Common::Archive *openCDArchive(const Common::Path &path, Common::String &error) {
	const Common::FSDirectory directory(path);
	Common::ScopedPtr<Common::SeekableReadStream> installer(directory.createReadStreamForMember(Common::Path(kCDInstaller)));
	if (!installer) {
		error = "The Safecracker CD installer sc32inst.exe is missing or unreadable.";
		return nullptr;
	}

	Common::ScopedPtr<CDArchive> archive(new CDArchive());
	return archive->load(*installer, error) ? archive.release() : nullptr;
}

} // namespace Safecracker
