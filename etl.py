import csv
import time
from typing import List, Dict

def extract(path: str, logger) -> List[Dict[str, str]]:
    logger.info("Extract: starting (reading %(path)s)")
    start = time.time()

    try:
        with open(path, newline="") as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        logger.debug("EXTRACT: raw row count = %d",(len(rows)))
        logger.info("EXTRACT: completed in %.2fs", time.time() - start)
        return rows 
    except Exception:
        logger.exception("EXTRACT: failed to read input")
        raise

def transform(rows: List[Dict[str,str]], logger) -> List[Dict]:
    logger.info("TRANSFORM: starting (validate & filter)")
    start = time.time()
    out = []
    for r in rows:
        rid = r.get("id")
        age_raw = r.get("age","").strip()
        try:
            age = int(age_raw)
        except Exception:
            logger.warning("TRANSFORM: invalid age for id=%s: %r", rid, age_raw)
            continue
        if age < 18:
            logger.info("TRANSFORM: filtering out id=%s (age=%d)", rid, age)
            continue
        out.append({"id":rid,
                    "name": r.get("name","").strip(),
                    "age": age})
    logger.debug("TRANSFORM: output row count = %d", len(out))
    logger.info("TRANSFORM: completed in %.2fs", time.time() - start)
    return out

def load(rows: List[Dict], out_path: str, logger) -> None:
    logger.info("LOAD: started (writing to %s)", out_path)
    start = time.time()
    try:
        keys = ["id","name","age"]
        with open(file=out_path, mode="w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            writer.writerows(rows)
            logger.info("LOAD: saved %d rows to %s", len(rows), out_path)
            logger.info("LOAD: completed in %.2fs", time.time() - start)
    except Exception:
        logger.exception("LOAD: failed to write output")
        raise

