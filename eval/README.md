# eval/

The credibility part. This folder will hold labeled multi-person conversations plus a
runner that reports numbers (M6):

- **False-interruption rate**: how often the agent spoke when it shouldn't have.
- **Response latency**: time from the end of the human turn to the agent's first audio.
- **Addressed-detection precision / recall**.

Data is synthetic (LLM-written standups rendered with different TTS voices, with
"should speak / should not speak" labels). No real meeting audio. Raw results and error
analysis go to the private notes repo (`eval-findings/`), and only summaries come here.
