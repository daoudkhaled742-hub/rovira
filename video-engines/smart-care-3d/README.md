# Smart Care 3D ad engine

Blender (`pip install bpy`) Cycles shots, interpolated with RIFE, composited with logo transitions.

1. `glb/gls.glb`: "Mercedes Benz GLS 580" by Joses2009 (Sketchfab, CC-BY), from Objaverse. Not stored here; credit is required.
2. `rife.onnx`: `rife49_ensemble_True_scale_1_sim.onnx` from `yuvraj108c/rife-onnx` on Hugging Face. Not stored here.
3. `voice_f.wav`: the recorded voice. Not stored here.
4. `caps.py` then `mkov.py` then `node ov.cjs 0 1659 ov` for captions, `audio.py` for the mix, `all.sh` for the rest (resumable).

Paths in `all.sh` and `pv.sh` point at the working folder; adjust them.
No logo or plate appears while the script talks about other shops.
