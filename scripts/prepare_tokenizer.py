from __future__ import annotations

import json
import sys
from pathlib import Path

import hydra
from omegaconf import DictConfig, OmegaConf

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from property_to_selfies_tokenizer.ape_tokenizer import APETokenizer
from property_to_selfies_tokenizer.data import load_selfies_data
from property_to_selfies_tokenizer.tokenizer_utils import (
    diagnose_tokenizer,
    load_hf_or_local_tokenizer,
)


@hydra.main(version_base="1.3", config_path="../configs", config_name="prepare_tokenizer.yaml")
def main(cfg: DictConfig) -> None:
    if cfg.get("print_config"):
        print(OmegaConf.to_yaml(cfg, resolve=True))

    print(f"loading data from {cfg.data.csv_path}", flush=True)
    data = load_selfies_data(cfg.data.csv_path, selfies_column=cfg.data.selfies_column)
    print(f"loaded {len(data.selfies)} SELFIES", flush=True)

    tok_cfg = cfg.tokenizer
    if tok_cfg.source == "hf":
        print(f"loading Hugging Face tokenizer {tok_cfg.hf_repo_id}", flush=True)
        tokenizer = load_hf_or_local_tokenizer(
            tok_cfg.hf_repo_id,
            tok_cfg.hf_filename,
            tok_cfg.local_path,
            tok_cfg.get("hf_local_path"),
        )
        output_path = Path(tok_cfg.local_path)
    elif tok_cfg.source == "train":
        print(
            "training APE tokenizer "
            f"(max_vocab_size={tok_cfg.max_vocab_size}, "
            f"min_freq_for_merge={tok_cfg.min_freq_for_merge})",
            flush=True,
        )
        tokenizer = APETokenizer()
        tokenizer.train(
            data.selfies,
            max_vocab_size=tok_cfg.max_vocab_size,
            min_freq_for_merge=tok_cfg.min_freq_for_merge,
            show_progress=True,
        )
        output_path = Path(tok_cfg.trained_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        tokenizer.save_vocabulary(output_path)
    else:
        raise ValueError(f"Unsupported tokenizer source: {tok_cfg.source!r}")

    report = diagnose_tokenizer(
        tokenizer,
        data.selfies,
        max_length=cfg.diagnostics.max_length,
    )
    report_path = output_path.with_name("diagnostics.json")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    with report_path.open("w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(json.dumps(report, indent=2))
    print(f"tokenizer: {output_path}")
    print(f"diagnostics: {report_path}")


if __name__ == "__main__":
    main()
