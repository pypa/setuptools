``exclude-package-data`` matching and package discovery
(``packages.find``'s ``exclude``/``include``) are now insensitive to Unicode
normalization form, as ``MANIFEST.in`` matching already was. A pattern
authored in one form (e.g. NFC, as typically saved by editors) now matches a
name stored on disk in another (e.g. NFD, as produced by macOS APFS/HFS+).
Previously an ``exclude-package-data`` entry could silently fail to drop a
non-ASCII-named data file from the built distribution, and an ``exclude``
pattern could silently fail to drop a non-ASCII-named package -- see
GHSA-h35f-9h28-mq5c.
