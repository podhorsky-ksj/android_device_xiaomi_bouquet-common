#!/bin/bash
#
# Copyright (C) 2016 The CyanogenMod Project
# Copyright (C) 2017-2020 The LineageOS Project
#
# SPDX-License-Identifier: Apache-2.0
#

set -e

script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
export PYTHONPATH="$script_dir/../../../tools/extract-utils"
export PYTHONDONTWRITEBYTECODE=1
exec python3 "$script_dir/extract-files.py" "$@"
