# RAG Explained Visually

Obscure has twelve minutes to get a baby dragon onto the last sky ferry. Zeno Sensei uses the fictional Cloudline handbook to show how a retrieval-augmented generation system works and how to tell when it fails.

## Render on Windows

Install uv and FFmpeg and make sure both are on PATH. Everything else needed for playback is pre-rendered or installed by uv. Run from the folder containing episode.py.

    uv run episode.py

This writes RAG_Lavender.mp4 and RAG_Lavender.srt using free offline speech. FFmpeg with Flite uses RMS and SLT. Windows can fall back to installed English System.Speech voices. Manrope and Space Grotesk ship in fonts/ with their SIL Open Font Licenses. No Node.js or Blender installation is needed to render the episode.

    uv run episode.py --height 2160 --check
    uv run episode.py --height 1080

The first command tests two frames per line and writes thumbnails to .episode. The second renders a full HD draft. Use --time to print the chapter starts for the chosen voices. --gemini always enables the paid voice path even with --check or --time.

## Final voice and UHD export

After picture and dialogue approval, create environment/.env with GEMINI_API_KEY set to your own local key. The file is ignored. To create an empty template without overwriting an existing key, run

    New-Item -ItemType Directory -Force environment | Out-Null
    if (!(Test-Path environment/.env)) { Copy-Item .env.example environment/.env }

After entering the key locally, run

    uv run --env-file environment/.env episode.py --gemini
    Start-Process .\RAG_Final.mp4

This requests Achird and Leda from Gemini with the same model configuration as our Astra project. Confirm model availability and billing for your account first. There are 99 spoken takes. The script caches successful requests in voices and pauses between new takes. A quota error can be resumed with the same command once quota is available. Only spoken lines and voice directions are sent. Do not commit keys, caches or recordings.

The final is 3840 × 2160, H.264, 24 fps, with motion sampled at 24 fps and an AAC dialogue and effects mix. Diagrams and text render at export resolution. Existing character sprites and scenic backdrops are scaled from raster art. The separate RAG_Final.srt follows the voice durations, with approximate phrase timing. The video also has open captions. Add the clickable YouTube Subscribe element over the central badge in the final eight seconds. Review the final audio, pronunciation and timing before publication.

## Lavender cut

The voice cache and dialogue are unchanged from Journey. Space Grotesk sets the titles and diagrams. Manrope sets the high-contrast speech captions. The animated waveform beside each speaker follows the mouth cues. Dashboard panels are drawn at the selected resolution.

The twelve active AI-generated environments share a lavender sci-fi palette. The archive uses world1, the terminal at dusk uses world3, the flight route uses world4 and the checkpoint uses world5. Files world8 through world15 show the departure hall, scanner, ramen café, workstation, embedding space, servers, security gate and search archive. The settings map in render() and individual line overrides select the environments.

Ember enters from the edge with a 20-frame stride and a seven-frame turn. Optional regeneration uses Blender from the project root. Create art/steps first, run `blender -b -t 6 -P walk.py` and convert the numbered PNGs to matching WebP files at quality 95. The WebPs are already included. The arrival times, laptop projections and handbook gestures are in special(). The sliding diagram cues are in render(). Zeno uses arm frames in turn/reach76–83 with the established visor animation.

## Story

The episode opens at the ticket counter and rewinds to the chatbot answer. The first Flite draft of this edit runs about 9:05 including the eight-second end screen. All 99 takes are keyed separately. Keep your existing voices directory if updating a previous build. Rewritten lines will need new takes.

- In episode.py, special() controls the character shots, the cut dictionary selects reaction shots, and scene() draws the worked examples. Times are relative to each take. The quiz pauses follow the wording in dialogue.txt. If the questions change, update the pause tests as well.
- subtitles.py splits speech into short phrases and searches for quiet frames near the expected breaks. The embedded text and SRT use the same breakpoints. The timings are estimates.
- The isolated effect reel art/foley.wav was made with Sound. Only a few short cues are mixed underneath the voices.
- Optional Blender source for the airship, handbook and ramen is in props.py. From the project root run `blender -b -P props.py` and export the transparent PNGs to their matching WebP filenames at quality 96. The rendered assets are included.

## Editing

- dialogue.txt holds 23 scenes. Each header gives the scene key, title and environment. The first letter on each line identifies the speaker. The next two letters direct Obscure and Zeno respectively. C is calm, Q questioning, S surprised, J joyful, W wry and D concerned. The listener reacts with a slight delay. Keep cue order in sync with scene() in episode.py.
- performance.py reuses the stabilized Blender artwork from Learn With Obscure's Astra episode. The mouth and eyes are composited separately. speech_motion.py follows speech energy, not phonemes.
- ember.py builds a new 3D character with Blender 4.3 and renders nine transparent views. Optional regeneration from the project root uses `blender -b -t 6 -P ember.py`. Convert the resulting PNGs to matching WebP filenames at quality 95 before rendering the episode. The ready-to-use views are already in art.
- The search, scores, documents and examples are teaching illustrations, not a live RAG service. A 6 kg drake plus a 2 kg closed carrier qualifies under the current 8 kg rule. Adding the soup fails the weight test. The hypothetical 7 kg update applies tomorrow.

## Reading and attribution

- [Lewis et al., 2020](https://arxiv.org/abs/2005.11401) introduced the named RAG models, combining a neural retriever over Wikipedia with a sequence-to-sequence generator. Earlier research also combined retrieval with language models. Modern systems use a wider range of designs.
- [Azure AI Search overview](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview) covers chunking, retrieval, ranking, hybrid search and access controls. [AWS grounding and RAG](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-serverless/grounding-and-rag.html) covers external knowledge and context.
- [Morgan Stanley case study](https://openai.com/index/morgan-stanley/) describes an internal assistant for financial advisors. [GitHub Copilot Enterprise update](https://github.blog/changelog/2024-03-29-github-copilot-enterprise-march-2024-update/) describes retrieval for code and knowledge bases. The cabin function is an invented illustration.
- The cosine diagram uses unit directions at 0, 30 and 90 degrees. Cosine of 30 degrees is about 0.866. These are illustrative scores, not probabilities. The embedding map is illustrative too.
