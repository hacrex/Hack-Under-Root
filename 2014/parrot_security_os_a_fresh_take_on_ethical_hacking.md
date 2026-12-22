---
id: hur-2014-parrot-photo
status: draft
archive_year: 2014
category: Parrot Security OS
labels:
- Parrot Security OS
- Privacy
- Photography
description: Inspect the location information in your own JPEG and learn why a different desktop or a new filename offers little protection once you send the file.
---

# Before you share a photo from Parrot, check what travels with it

You've photographed a damaged laptop for a public repair forum. The picture shows the hinge, a piece of the lid and a perfectly blank wall. Nobody could recognise the room. Could a stranger still find out where you took it?

Possibly. A phone can save its location inside the same JPEG that carries the picture. Moving the file to a privacy-oriented system like Parrot Security OS leaves those details intact if you copy the bytes unchanged.

## Follow one picture from camera to attachment

Think of the shutter button as starting two jobs. The camera records the scene. Its software can also write notes about the exposure, the camera model and the time. The Exif format has room for GPS information when the camera has it and location recording is enabled.

Your picture viewer can draw the hinge without displaying a single one of those notes. An email program can send all of them without drawing the picture at all. Both programs have done their job.

Try the following on your own computer with a harmless photograph you own. Use a private folder and a local copy named `hinge.jpg`. On a Parrot installation with Phil Harvey's ExifTool available, run the following read-only query. You can use the same utility on another Linux desktop. There's no reason to upload the photograph to a web service to do this.

```bash
exiftool -a -G1 -s hinge.jpg
```

The options ask for duplicate tags, identify their groups and show short tag names. Look for GPSLatitude and GPSLongitude and the references indicating north or south and east or west. Keep the output private. Copying the whole listing into the forum would put you back where you started.

## Three results that deserve different answers

**You find a pair of coordinates.** Decide whether the recipient needs them. A repair technician needs the shape of the broken hinge. A friend trying to locate a damaged road might actually need the position. Make that decision before choosing which copy to send.

**You see the camera and time but no position.** That's evidence about this copy. Perhaps the phone never recorded a position. Perhaps a picture editor omitted it during export. You can't settle which happened by looking at this file alone.

**The program reports an error.** Check the filename, access permissions and whether another viewer can open the file. A failed read provides no assurance about the contents.

## Inspect the version that will leave the machine

Keep the original for yourself. If your editor offers an export without metadata, save that export under a different name. Run the same inspection on the export and compare both listings. A new name alone changes nothing inside a file. An editor may also retain a small preview or copy details into another metadata group.

Finally, open the exported picture at full size. Is there an asset sticker visible on the lid? Is the invoice reflected in the glossy screen? Those clues survive an immaculate metadata report.

For the broken hinge, a close crop of the damaged part may even get you a better answer from the repair forum.

[Parrot project background](https://parrotsec.org/docs/) · [ExifTool options and examples](https://exiftool.org/exiftool_pod.html) · [GPS tag reference](https://exiftool.org/TagNames/GPS.html)
