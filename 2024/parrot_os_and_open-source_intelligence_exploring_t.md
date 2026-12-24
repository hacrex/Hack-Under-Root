---
id: hur-2024-parrot-photo-timestamp
status: draft
archive_year: 2024
category: Linux
labels:
- Linux
- Parrot OS
- Photography
description: Read EXIF timestamps on your own photographs and separate a missing UTC offset from evidence that a picture was changed.
---

# Which time did the camera record? Compare an original photo with its export

A photograph appears in a report at 8:10 am. The copy on disk has a modification time of 2:40 am. Exactly five and a half hours separate the two. A time zone conversion is a plausible explanation. The numbers alone don't prove one happened.

For this Parrot OS exercise use a photograph you own and a copy exported from your usual editor. Keep the originals private. You only need a handful of fields for the comparison.

## Read the time fields together

With ExifTool installed, run this read-only query against the two practice files.

```bash
exiftool -a -G1 -s \
  -DateTimeOriginal -OffsetTimeOriginal \
  -CreateDate -ModifyDate -FileModifyDate \
  original.jpg export.jpg
```

The group names help separate fields that share a short name. `DateTimeOriginal` describes the recorded capture time. An accompanying `OffsetTimeOriginal` can supply the difference from UTC. The filesystem modification time describes a property of the file on disk and can change during copying or export.

If the original records 08:10 with an offset of +05:30, the corresponding instant is 02:40 UTC. First check how the filesystem time was displayed. Converting an already local display as though it were UTC would introduce another five-and-a-half-hour error.

## Export once with metadata disabled

Compare the two outputs. An editor may remove camera metadata while leaving a perfectly recognisable picture. If the offset is absent, report the local reading with the zone unknown. A workstation set to Indian time doesn't establish the camera's setting on the day of capture.

Repeat with a fresh test shot beside a clock you trust. A camera set ten minutes fast can write a precise offset and still give the wrong instant. Distinguish what's recorded, what can be converted and what another source actually corroborates.

[ExifTool EXIF tag definitions](https://exiftool.org/TagNames/EXIF.html)
