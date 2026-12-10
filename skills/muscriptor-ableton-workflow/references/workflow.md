# MuScriptor to Live

Read [MuScriptor 0.4.0](https://pypi.org/project/muscriptor/0.4.0/) for installation, supported PyTorch combinations and the model-weight license. Follow the project's Hugging Face login instructions and accept access terms for each selected model. The wrapper does not require copying credentials or weights into the project.

Run the commands from the skill directory. Substitute cuda for mps on a supported NVIDIA system. Install the als-generator skill alongside this skill to build a Set.

```bash
uv run --with 'muscriptor==0.4.0' python scripts/analyze_audio.py input.wav medium --model medium --device mps
python3 scripts/notes_to_als.py --bpm 120 --analysis Medium=medium/notes.json --output comparison.als
```

Use 120 only when that is the intended reference tempo for the Set. Read summary.json for a detected reference. If the tempo is half/double the real grid, correct it explicitly with --beat-scale 2 or 0.5 during analysis. Use --first-downbeat for a known pickup. When reports show placeholder BPM or a changing tempo, examine the source before selecting the grid.

For a comparison, also transcribe Large into a separate directory, then run:

```bash
python3 scripts/compare_models.py medium large comparison-report
python3 scripts/notes_to_als.py --bpm 120 --analysis Medium=medium/notes.json --analysis Large=large/notes.json --output comparison.als
```

The generated Set has one unclipped note track per instrument and model. It contains MIDI only; add the original audio at Arrangement beat zero (1.1.1), and make sure Warp is off when matching absolute onsets. Use stock instruments appropriate to your edition for listening and mute the other model's tracks when auditioning one. Check timing against a clear onset, a late note and any pickup. Use the raw transcription.mid when reproducing the export's variable tempo map; its start may be shifted to a musical bar anchor.
