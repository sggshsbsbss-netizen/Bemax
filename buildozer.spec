[app]
title = BEMAX Groww
package.name = bemaxgroww
package.domain = org.bemax

source.dir = .
source.include_exts = py,png,jpg,kv,atlas

version = 1.0

# Android Requirements
requirements = python3,kivy,requests,certifi,urllib3,idna,charset-normalizer

orientation = portrait
fullscreen = 0

# Android SDK / NDK Settings
android.api = 33
android.minapi = 21
android.ndk = 25b
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.permissions = INTERNET, ACCESS_NETWORK_STATE

[buildozer]
log_level = 2
warn_on_root = 1
