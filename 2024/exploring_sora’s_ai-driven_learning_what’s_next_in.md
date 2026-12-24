---
id: hur-2024-sora-physics-check
status: draft
archive_year: 2024
category: AI
labels:
- AI
- Education
- Video
description: Use frame positions and a control recording to distinguish a plausible generated demonstration from a measured physics experiment.
---

# Does the ball in a Sora clip move at constant speed? Give the class a ruler

A marble rolls smoothly across a desk in a generated video. Halfway through, it passes behind a book. Everyone in the class agrees the motion looks convincing. Ask where the marble should reappear and the agreement becomes much more interesting.

OpenAI's Sora research preview includes examples of simulated motion and describes limitations in physical interactions. You can teach a useful lesson with a published clip, a real recording and a few frames. Students don't need access to the generator.

## Predict the hidden position first

Choose footage with a fixed viewpoint and visible landmarks. For a control, record a rolling ball beside a ruler with a stationary camera. Use equal time steps and measure the same point on the ball each time.

Suppose the centre appears at 10, 16 and 22 cm at intervals of 0.2 seconds. Under a constant-speed assumption it travels 6 cm per interval. If the next two samples are hidden, predict 28 and 34 cm, then 40 cm at the first visible sample after them.

Pause before revealing the next frame. Ask students what would make their prediction unfair. Friction, a tilted surface or a collision behind the book could all change the speed.

## Check the camera before blaming the physics

In the generated clip, use pixels when no actual scale is available. Track a corner of the desk too. If that corner moves, the camera or the apparent geometry has changed. A shift in screen position alone can't establish acceleration. If the clip changes playback speed, equal frame counts may also represent different intervals in the depicted scene.

Have each group report one observation, one assumption and one competing explanation. A jump after an obstruction is worth investigating. Calling it a violation of a physical law takes stronger evidence than a single view can provide.

The real recording supplies the measurements. The generated clip gives the class a reason to question them.

[OpenAI's video generation research and limitations](https://openai.com/index/video-generation-models-as-world-simulators/)
