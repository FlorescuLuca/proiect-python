import argparse
import requests

from pipeline import Pipeline
from prediction_model import Prediction_model


class Main:
    @staticmethod
    def main() -> None:
        parser = argparse.ArgumentParser()
        parser.add_argument(
            "command",
            choices=[
                "discover-all",
                "discover-new",
                "scrape-pending",
                "test-model",
                "save-model",
                "predict-listings",
            ],
            help="Workflow to execute",
        )
        args = parser.parse_args()
        with requests.Session() as session:
            if args.command == "discover-all":
                Pipeline.discover_all(session)
            elif args.command == "discover-new":
                Pipeline.discover_new(session)
            elif args.command == "scrape-pending":
                Pipeline.scrape_pending(session)
            elif args.command == "test-model":
                Prediction_model.test_model()
            elif args.command == "save-model":
                Prediction_model.save_model()
            elif args.command == "predict-listings":
                Pipeline.predict_listings()


if __name__ == "__main__":
    Main.main()
