"""make.fun Growth entry: writes one text to /output/entry.txt."""
import os

ENTRY = "FORMULA: [CHARACTER SHEET + seed 42 + ref image] + [STYLE: Pixar-style 3D, 9:16, 24fps, soft warm light] + [SCENE PROMPT: who/where/action/mood] + [SOUND: 1 voice/character + rain/piano bed].\nWORKFLOW: 1) Lock character sheet & seed 42. 2) Storyboard 3 scenes. 3) Gen image per scene from ref. 4) Image-to-video, 5s each. 5) Mix voice+SFX+music. 6) Check frame 1 vs ref; reject drift >5%.\nTOOLS: Midjourney (stills) + Runway/Kling (video) + ElevenLabs (voice) + CapCut (edit).\nLOCKS: Character: same sheet+seed+ref every scene. Sound: Milo's warm meow, one ElevenLabs voice; soft rain + gentle piano throughout. Quality: 9:16, 24fps, one style, motion strength 5, no camera shake.\nMILO: S1 rain walk, lantern unlit, rain SFX. S2 lantern glows gold, rain turns to sparkles, piano swells. S3 friends share light under one umbrella, meow + warm chord.\nCARRY-OVER: next scene starts from previous scene's last frame + same seed/sheet/voice; re-check drift each scene."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
