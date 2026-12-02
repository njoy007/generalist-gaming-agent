# Important Discussions & Domain Caveats

- **Real-Time vs. Turn-Based**: Unlike text/turn-based benchmarks, the game clock continues running during model inference. High-latency VLM calls (>500ms) will cause the agent to miss physics frames in action/racing/platformer games.
- **Partial Information & Briefs**: Each game provides a short brief detailing goals and controls. Parsing this brief at episode start into structured keybindings/objectives is critical.
- **Action Grounding**: Mapping visual observations to precise mouse coordinates and key holds (not just single key taps) is essential for real-time control.
