# /*############################################################################
#   # Copyright (C) 2020 Intel Corporation
#   #
#   # SPDX-License-Identifier: MIT
#   ############################################################################*/
"""
Check for structures which are not present in ABI tests.
"""
# pylint: disable=invalid-name,consider-using-f-string

# To run this script:
# 1. Install clang
# 2. Install clang python binding (pip3 install clang)
# 3. export LD_LIBRARY_PATH=<path to clang SO lib>

import argparse
import os
import glob
import re
import sys
import clang.cindex

ignore_list = [
    'mfxEncryptedData', 'mfxSyncPoint', 'mfxSession', 'mfxLoader', 'mfxConfig'
]

structures = {}


def declared_in(node, header):
    """True if the node is declared in the header itself, not in an include"""
    loc_file = node.location.file
    return loc_file is not None and os.path.realpath(
        loc_file.name) == os.path.realpath(header)


def find_structs(node, header):
    """Find structures declared in the header (not in headers it includes)"""
    if node.kind == clang.cindex.CursorKind.TYPEDEF_DECL:
        sp = node.underlying_typedef_type.spelling
        if sp.startswith("struct") and declared_in(
                node, header
        ):  # this is trick. Don't know right way to assotiate typedef with referenced node
            structures[node.displayname] = node.displayname
    # Recurse for children of this node
    for c in node.get_children():
        find_structs(c, header)


parser = argparse.ArgumentParser(
    description=
    'Searches for the structs with missed ABI backward compatibility tests.')
parser.add_argument('-i', '--ifolder', help='Input folder with header files.')
parser.add_argument(
    '-t',
    '--test_file',
    action='append',
    required=True,
    help='File with ABI tests; may be repeated and may contain glob patterns.')

args = parser.parse_args()

errCount = 0
state = 'search'
for filename in glob.glob(os.path.join(args.ifolder, '*.h')):
    print("Parsing of " + filename)
    index = clang.cindex.Index.create()
    tu = index.parse(filename, ["-DONEVPL_EXPERIMENTAL"])
    find_structs(tu.cursor, filename)

print(structures)
print("Found structures: {}".format(len(structures)))

test_files = []
for pattern in args.test_file:
    test_files.extend(sorted(glob.glob(pattern)))
if not test_files:
    print("No test files match: {}".format(args.test_file))
    sys.exit(-1)

data = ""
for test_file in test_files:
    print("Parsing of test file: " + test_file)
    with open(test_file, 'r', encoding="utf-8") as file:
        data += file.read() + "\n"

for s in structures:
    if not re.search(r'\b' + re.escape(s) + r'\b', data):
        if s not in ignore_list:
            print("struct {} missed".format(s))
            errCount = errCount + 1

if errCount == 0:
    print("Passed")
else:
    print("Failed with {} errors.".format(errCount))

sys.exit(-errCount)
