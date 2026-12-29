
[app]

title = JARVEZ 7.0

package.name = jarvez
package.domain = org.jarvez

source.dir = .
source.include_exts = py,kv,png,jpg,json,atlas

version = 7.0

requirements = python3,kivy,requests

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,RECORD_AUDIO

android.api = 33
android.minapi = 23

[buildozer]

log_level = 2
warn_on_root = 1
