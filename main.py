# main.py — demo runner for SupportFlow
import argparse
import pandas as pd
from agents.orchestrator import Orchestrator
from evaluations.evaluate import run_evaluation

def demo(csv_path, limit=200):
    df = pd.read_csv(csv_path)
    df = df.head(limit)
    orch = Orchestrator(verbose=True)
    results = orch.run_batch(df)
    # save results & metrics
    df_out = results['processed_df']
    df_out.to_csv('logs/processed_tickets.csv', index=False)
    print("Demo finished. Processed rows:", len(df_out))
    # run quick evaluation if labels exist
    if 'category' in df_out.columns:
        run_evaluation(df_out)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["demo","eval"], default="demo")
    parser.add_argument("--input", default="data/supportflow_synthetic.csv")
    parser.add_argument("--limit", type=int, default=200)
    args = parser.parse_args()

    if args.mode == "demo":
        demo(args.input, limit=args.limit)
    else:
        df = pd.read_csv(args.input)
        run_evaluation(df)
