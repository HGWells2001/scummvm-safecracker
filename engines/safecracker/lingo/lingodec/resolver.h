/*
 * This Source Code Form is subject to the terms of the Mozilla Public
 * License, v. 2.0. If a copy of the MPL was not distributed with this
 * file, You can obtain one at https://mozilla.org/MPL/2.0/.
 */

#ifndef SAFECRACKER_LINGODEC_RESOLVER_H
#define SAFECRACKER_LINGODEC_RESOLVER_H

namespace SafecrackerLingoDec {

struct Script;
struct ScriptNames;

class ChunkResolver {
public:
	ChunkResolver() {}
	virtual ~ChunkResolver() {}
	virtual Script *getScript(int32 id) = 0;
	virtual ScriptNames *getScriptNames(int32 id) = 0;
};

}

#endif // SAFECRACKER_LINGODEC_RESOLVER_H
