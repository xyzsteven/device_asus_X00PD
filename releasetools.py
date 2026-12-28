"""TWRP install messages, in the style of the official Nusantara 11 zips."""

import re
import zlib

LINE = "-" * 46


def FullOTA_InstallBegin(info):
  prop = info.info_dict["build.prop"].get
  # A gzip kernel followed by the device trees: only the gzip part is unpacked.
  image = zlib.decompressobj(31).decompress(info.input_zip.read("BOOT/kernel"))
  kernel = re.search(br"Linux version (\S+)", image).group(1).decode()
  for text in (
      LINE,
      "              Nusantara Project",
      "               by Team Nad",
      LINE,
      " Version: " + prop("ro.nad.build.version") + " " + prop("ro.nad.build.type"),
      " Android version: " + prop("ro.build.version.release"),
      " Build id: " + prop("ro.build.id"),
      " Build date: " + prop("ro.build.date"),
      " Security patch: " + prop("ro.build.version.security_patch"),
      " Device: ASUS ZenFone Max M1 (" + prop("ro.nad.device") + ")",
      " Kernel: " + kernel,
      " Maintainer: xyzsteven",
      LINE):
    info.script.Print(text)


def FullOTA_InstallEnd(info):
  for text in (" ", LINE, " Nusantara is installed. Enjoy!", LINE):
    info.script.Print(text)
