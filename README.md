# Nusantara 10 device tree for the ASUS ZenFone Max M1 (X00P / X00PD)

The device tree for an **unofficial** Nusantara Project Android 10 build with a Linux 4.19 kernel.
The build with Linux 4.9 is on branch `nad-10`.
It is based on the CorvusROM tree and keeps its full history.

> [!WARNING]
> This ROM has only been tested on one X00PD. Back up your data first, and use it at your own risk.

## Status

| Feature | Status |
|---|---|
| Boot, display, touch | Working |
| Wi-Fi, Bluetooth, 4G data, phone calls | Working |
| Sound, front and rear camera | Working |
| Fingerprint, micro SD, USB | Working |
| Suspend | Working |
| Calls over Bluetooth, wired headset, Wi-Fi hotspot | Not tested on 4.19 |
| KernelSU-Next root and boot scripts | Working |
| GPS | Partly tested |
| SELinux | Enforcing |

GPS receives satellite signals, but a position fix is not verified yet. The hardware video decoder handles up to
1080p at 30 fps. Encryption is optional and off after a data format.
Builds are signed with the private keys in `vendor/asus/X00P-keys`. Without that folder the public test keys are used;
do not share such a build as a release.

## What is needed

| Path in the source | Content |
|---|---|
| `device/asus/X00P` | This repository |
| `vendor/asus/X00P` | Vendor blobs, based on [CorvusRom-Devices/vendor_asus_X00P](https://github.com/CorvusRom-Devices/vendor_asus_X00P) |
| `kernel/asus/X00P` | Branch `x00pd-4.9-ksu` of the X00PD 4.9 kernel. The ROM is still compiled against its headers |
| `kernel/asus/X00P-4.19/Image.gz-dtb` | The kernel of the boot image, built from [kernel_asus_X00PD-4.19](https://github.com/xyzsteven/kernel_asus_X00PD-4.19) |
| `prebuilts/clang/host/linux-x86/clang-r416183b` | AOSP Clang r416183b |

## Building

1. Get the source with branch `10` of the [Nusantara manifest](https://github.com/NusantaraProject-ROM/android_manifest)
   and add the folders above. Build the 4.19 kernel first and copy its image to the path in the table.
2. Apply the patches from the top of the source, once:

   ```sh
   for p in "$PWD"/device/asus/X00P/patches/*/*.patch; do
     git -C "$(basename "$(dirname "$p")" | tr _ /)" apply "$p"
   done
   ```

3. Build:

   ```sh
   export LC_ALL=C MKE2FS_CONFIG="$PWD/system/extras/ext4_utils/mke2fs.conf"
   source build/envsetup.sh
   lunch nad_X00P-userdebug
   m nad
   ```

`MKE2FS_CONFIG` is needed on newer Linux systems, whose `/etc/mke2fs.conf` has options the Android 10 tools do not know.
The kernel build also needs `bc`.

## Patches

| Repository | Fix |
|---|---|
| `art` | The app compiler crashed on Dialer, Telegram, Instagram and others |
| `frameworks/base` | System UI crashed on the first boot after a data format |
| `packages/apps/Gallery2` | Gallery crashed when a photo without a MIME type was tapped |
| `packages/apps/Launcher3` | The launcher crashed when leaving the home screen settings |
| `vendor/nusantara` | Lets the boot image use the separately built 4.19 kernel |

## Credits

- [Nusantara Project](https://github.com/NusantaraProject-ROM) for the ROM
- [CorvusRom-Devices](https://github.com/CorvusRom-Devices/device_asus_X00P) for the device tree and vendor blobs, and everyone in the commit history who worked on them
- [danascape](https://github.com/danascape) for the StormBreaker X00P 4.9 and 4.19 kernel trees
- [Mi-Thorium](https://github.com/Mi-Thorium) for the MSM8937 4.19 kernel and drivers
- [KernelSU-Next](https://github.com/KernelSU-Next/KernelSU-Next) for the root support
- The LineageOS and Android Open Source Project communities, ASUS and Qualcomm
- [Claude](https://claude.com/claude-code) by Anthropic for help with debugging, development and documentation

## Specifications

| Feature                 | Specification                     |
| :---------------------- | :-------------------------------- |
| CPU                     | Octa-core 1.4 GHz Cortex-A53      |
| Chipset                 | Qualcomm MSM8937 Snapdragon 430   |
| GPU                     | Adreno 505                        |
| Memory                  | 3 GB                            |
| Shipped Android Version | 8.0.0 (upgradable to Android 10)                            |
| Storage                 | 32 GB                          |
| MicroSD                 | Up to 256 GB                      |
| Battery                 | 4000 mAh (non-removable)          |
| Dimensions              | 147.3 x 70.9 x 8.7 mm             |
| Display                 | 720 x 1440 pixels, 5.45" IPS LCD   |
| Rear Camera             | 13 MP, LED flash                  |
| Front Camera            | 8 MP , LED flash                              |
| Release Date            | October 2018                         |
