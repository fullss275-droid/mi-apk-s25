[app]
title = Mi App S25
package.name = miapps25
package.domain = org.miapp
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3==3.11.8,hostpython3==3.11.8,kivy==2.3.1
orientation = portrait
fullscreen = 0
android.api = 33
android.build_tools = 33.0.2
android.accept_sdk_license = True
android.minapi = 21
android.archs = arm64-v8a
android.ndk = 25b


[buildozer]
log_level = 2
warn_on_root = 1
