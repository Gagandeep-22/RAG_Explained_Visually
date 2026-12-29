# RAG Explained Visually

Obscure has twelve minutes to get a baby dragon onto the last sky ferry. Zeno Sensei uses the fictional Cloudline handbook to show how a retrieval-augmented generation system works and how to tell when it fails.

## Render on Windows

Install uv and FFmpeg and make sure both are on PATH. Everything else needed for playback is pre-rendered or installed by uv. Run from the folder containing episode.py.

    uv run episode.py

This writes RAG_Flight.mp4 and RAG_Flight.srt using free offline speech. FFmpeg with Flite uses RMS and SLT. Windows can fall back to installed English System.Speech voices. Manrope and Space Grotesk ship in fonts/ with their SIL Open Font Licenses. No Node.js or Blender installation is needed to render the episode.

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

This requests Achird and Leda from Gemini with the same model configuration as our Astra project. Confirm model availability and billing for your account first. There are 123 spoken takes. The script caches successful requests in voices and pauses between new takes. A quota error can be resumed with the same command once quota is available. Only spoken lines and voice directions are sent. Do not commit keys, caches or recordings.

The final is 3840 × 2160, H.264, 24 fps, with motion sampled at 24 fps and an AAC dialogue and effects mix. Diagrams and text render at export resolution. Existing character sprites and scenic backdrops are scaled from raster art. The separate RAG_Final.srt follows the voice durations, with approximate phrase timing. The video also has open captions. Add the clickable YouTube Subscribe element over the central badge in the final eight seconds. Review the final audio, pronunciation and timing before publication.

## Flight cut

The voice cache and dialogue are unchanged from Lavender. Space Grotesk sets the titles and diagrams. Manrope sets the high-contrast speech captions. The animated waveform beside each speaker follows the mouth cues. Dashboard panels are drawn at the selected resolution.

The twelve active AI-generated environments use realistic interiors and lighting with lavender accents. The archive uses world1, the terminal at dusk uses world3, the flight route uses world4 and the checkpoint uses world5. Files world8 through world15 show the departure hall, scanner, ramen café, workstation, embedding space, servers, security gate and search archive. The settings map in render() and individual line overrides select the environments.

Ember enters from the edge with a 20-frame stride and a seven-frame turn. Optional regeneration uses Blender from the project root. Create art/steps first, run `blender -b -t 6 -P walk.py` and convert the numbered PNGs to matching WebP files at quality 95. The WebPs are already included. The arrival times, laptop projections and handbook gestures are in special(). The sliding diagram cues are in render(). Zeno uses the new arm frames in art/cast with the established visor animation.

Ember can also hop, glide and descend. The 48 Blender poses in art/motion cover one wingbeat, breathing and a landing turn. To regenerate them, run `blender -b -t 6 -P flight.py` and pack each group of four consecutive 576-pixel frames into a two-by-two WebP sheet in reading order, starting with beat0.webp. The renderer loads the supplied sheets directly.

The hosts use new Blender renders at 48 samples. Obscure is 1024 px square and Zeno is 960 px square. The original character files stay outside the repo. The optional actors.py export takes the matching Obscure_Astra.blend or Astra_Zeno_Turn.blend and a pre-existing output directory, for example `blender -b Astra_Zeno_Turn.blend -P actors.py -- /tmp/cast`. The exported PNGs are intermediates. The ready-made WebP assets in art/cast include filtered base renders and crops for the mouth and arm poses. Keep the full directory when copying the project.

## Story

Ember needs the last ferry home because he can only fly as far as the fridge. The entire visual lesson, quiz and boarding payoff come before the airline example. The story switches to a travel app at 08:57 and the Python walkthrough begins at 09:49. The Flite draft runs about 11:12 including the eight-second end screen. All 123 takes are keyed separately. Keep your existing voices directory if updating a previous build. Rewritten lines will need new takes.

- In episode.py, special() controls the character shots, the cut dictionary selects reaction shots, and scene() draws the worked examples. Times are relative to each take. The quiz pauses follow the wording in dialogue.txt. If the questions change, update the pause tests as well.
- subtitles.py splits speech into short phrases and searches for quiet frames near the expected breaks. The embedded text and SRT use the same breakpoints. The timings are estimates.
- The isolated effect reel art/foley.wav was made with Sound. Only a few short cues are mixed underneath the voices.
- Optional Blender source for the airship, handbook and ramen is in props.py. From the project root run `blender -b -P props.py` and export the transparent PNGs to their matching WebP filenames at quality 96. The rendered assets are included.

## Editing

- dialogue.txt holds 27 scenes. Each header gives the scene key, title and environment. The first letter on each line identifies the speaker. The next two letters direct Obscure and Zeno respectively. C is calm, Q questioning, S surprised, J joyful, W wry and D concerned. The listener reacts with a slight delay. Keep cue order in sync with scene() in episode.py.
- performance.py animates fresh renders of the established Blender models from Learn With Obscure's Astra episode. The mouth and eyes are composited separately. speech_motion.py follows speech energy, not phonemes.
- ember.py builds a new 3D character with Blender 4.3 and renders nine transparent views. Optional regeneration from the project root uses `blender -b -t 6 -P ember.py`. Convert the resulting PNGs to matching WebP filenames at quality 95 before rendering the episode. The ready-to-use views are already in art.
- The search, scores, documents and examples are teaching illustrations, not a live RAG service. A 6 kg drake plus a 2 kg closed carrier qualifies under the current 8 kg rule. Adding the soup fails the weight test. The hypothetical 7 kg update applies tomorrow.

## Reading and attribution

- [Lewis et al., 2020](https://arxiv.org/abs/2005.11401) introduced the named RAG models, combining a neural retriever over Wikipedia with a sequence-to-sequence generator. Earlier research also combined retrieval with language models. Modern systems use a wider range of designs.
- [Azure AI Search overview](https://learn.microsoft.com/en-us/azure/search/retrieval-augmented-generation-overview) covers chunking, retrieval, ranking, hybrid search and access controls. [AWS grounding and RAG](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-serverless/grounding-and-rag.html) covers external knowledge and context.
- [Morgan Stanley case study](https://openai.com/index/morgan-stanley/) describes an internal assistant for financial advisors. [GitHub Copilot Enterprise update](https://github.blog/changelog/2024-03-29-github-copilot-enterprise-march-2024-update/) describes retrieval for code and knowledge bases. The cabin function is an invented illustration.
- The cosine diagram uses unit directions at 0, 30 and 90 degrees. Cosine of 30 degrees is about 0.866. These are illustrative scores, not probabilities. The embedding map is illustrative too.

## Try the airport scene (09:11 in the offline draft)

Run `uv run baggage.py` to see the exact prompt without making an API request. The fictional policies live in `fares.txt`. Each row is one passage. Change Basic to Flex in the question in baggage.py and rerun. The reference switches from B1 to F1. For 8 kg total, the Basic passenger is 1 kg over and the Flex passenger has 2 kg left.

The tiny retriever expects the exact fare, bag type and word "bags". Use it for the sample questions only. It cannot interpret arbitrary wording or negation. The earlier embedding and ranking scenes illustrate more advanced retrieval. If a rule is ambiguous or absent, the demo asks for clarification. The video uses scripted example answers.

For optional live generation, set CHAT_URL to your trusted provider's full chat completions endpoint, CHAT_MODEL to a supported model and CHAT_KEY to its bearer token in your ignored environment/.env. Run `uv run --env-file environment/.env baggage.py --live`. This sends the prompt to that endpoint and may incur charges. These settings are independent from the episode's Gemini speech settings.
