# Machine-learning pipeline

Place the anonymized ULB/Kaggle `creditcard.csv` file in `dataset/`. It must include `Time`, `Amount`, `V1` ... `V28`, and target `Class`.

Run `python training/train.py` from the repository root after installing `backend/requirements.txt`. The script uses a stratified holdout set, fits preprocessing only on training data, compares models using average precision, and writes the selected pipeline plus evaluation metrics. Never use real card credentials.
