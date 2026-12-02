# Budgets & Timeouts

1. **Real-Time Action Latency**:
   - Games run in real time while the clock ticks. Inference + action selection must target low latency (e.g., <100–250 ms per decision cycle depending on game genre) to avoid falling behind real-time physics.
2. **Kaggle Compute & Memory Ceilings**:
   - Respect Kaggle Notebook GPU/CPU RAM limits and disk quotas when bundling foundation/vision-language models or RL policies.
   - Use quantized/compiled weights (e.g., INT8/FP16/GGUF/ONNX) where appropriate to fit within Kaggle runtime memory and timeout budgets.
3. **Evaluation Timeout**:
   - Ensure the agent cleanly handles game resets, timeouts, and unresponsive states without hanging the evaluation harness.
