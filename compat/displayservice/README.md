# Legacy camera display-service compatibility

The stock 32-bit camera HAL links the AOSP display-service 1.0 C++ ABI.
Android 17 removed that library; Lineage provides the same HIDL methods and
types under `lineage.frameworks.displayservice` instead. Merely renaming the
library would not preserve C++ symbol names or HIDL interface descriptors.

The reference `1.0` declarations and frozen hashes come from the parent of
removal commit `928ad43` in frameworks/hardware/interfaces. They are
byte-identical to that revision. The Lineage declarations match apart from
their package namespace. The adapter consumes Lineage's generated sources
and headers, restoring only the C++ namespace/include paths to `android`.
Lineage's wire descriptors, method order, and hash chains remain unchanged.
The library uses the original SONAME and C++ ABI. No proprietary camera blob
or compiled ELF is rewritten. SurfaceFlinger's existing
`surfaceflinger/register_displayservice` option publishes the Lineage service.
The upstream manifest fragment stops at FCM 6; whyred currently declares FCM 7.
A device-specific system_ext fragment uses VINTF's `override="true"` to
replace that declaration without the cutoff. libvintf merges system_ext
after system, so this does not depend on directory enumeration order.
The upstream module remains installed because SurfaceFlinger requires it;
a build-module override alone does not remove that install dependency.
The device's existing vendor hwservice-context file maps the Lineage name
to the platform's public `fwk_display_hwservice` type, preserving the
existing camera-client and SurfaceFlinger-server permission rules.

Only the adapter is installed as the old library name. The reference AOSP
declarations are not exposed as a second build/install module.

Validation:

```
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s \
  device/xiaomi/bouquet-common/compat/displayservice -p 'test_*.py'
out/host/linux-x86/bin/hidl-gen -Lhash \
  -randroid.frameworks.displayservice:device/xiaomi/bouquet-common/compat/displayservice \
  -randroid.hidl:system/libhidl/transport android.frameworks.displayservice@1.0
```

The hash output must match `current.txt`. Also verify the installed ELF32
exports every display-service symbol imported by camera.sdm660.so, contains
Lineage wire descriptors but the original SONAME/C++ namespace, and that the
Lineage service is present in the framework VINTF manifest. Runtime camera
and callback behavior must still be tested on the device.
