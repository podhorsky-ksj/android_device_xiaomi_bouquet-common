#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Restore only the generated display API's C++ namespace and include paths.

Input is generated from the unmodified Lineage HIDL declarations. Wire
descriptors, method order, and hash chains remain Lineage's originals.
"""
import argparse
from pathlib import Path
import re


def adapt(source):
    descriptors = re.findall(r'"lineage\.frameworks\.displayservice@1\.0::[^"\n]+"', source)
    result = source.replace('namespace lineage {', 'namespace android {')
    result = result.replace('::lineage::frameworks::displayservice',
                            '::android::frameworks::displayservice')
    result = result.replace('lineage/frameworks/displayservice/',
                            'android/frameworks/displayservice/')
    result = result.replace('LINEAGE_FRAMEWORKS_DISPLAYSERVICE_',
                            'ANDROID_FRAMEWORKS_DISPLAYSERVICE_')
    if 'namespace lineage {' in result or '::lineage::frameworks::displayservice' in result:
        raise ValueError('unadapted C++ display namespace')
    if re.findall(r'"lineage\.frameworks\.displayservice@1\.0::[^"\n]+"', result) != descriptors:
        raise ValueError('wire descriptors changed')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('sources', type=Path, nargs='+')
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    names = set()
    for source in args.sources:
        if source.name in names or source.suffix not in ('.cpp', '.h'):
            raise ValueError(f'unexpected or duplicate input: {source}')
        names.add(source.name)
        target = args.output_dir / source.name
        if source.resolve() == target.resolve():
            raise ValueError('source must remain unchanged')
        target.write_text(adapt(source.read_text()))


if __name__ == '__main__':
    main()
