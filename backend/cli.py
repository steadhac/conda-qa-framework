"""
Command-line interface for Iris species prediction.
"""
import argparse
import sys
from typing import Optional
import joblib
import numpy as np


def load_model():
    """Load the trained model."""
    try:
        return joblib.load("iris_model.pkl")
    except FileNotFoundError:
        print("Error: Model file 'iris_model.pkl' not found.", file=sys.stderr)
        print("Please ensure the backend server has been started at least once to train the model.", file=sys.stderr)
        sys.exit(1)


def predict_species(sepal_length: float, sepal_width: float, 
                   petal_length: float, petal_width: float) -> tuple[str, float]:
    """
    Predict iris species from measurements.
    
    Args:
        sepal_length: Sepal length in cm
        sepal_width: Sepal width in cm
        petal_length: Petal length in cm
        petal_width: Petal width in cm
    
    Returns:
        Tuple of (species_name, confidence_score)
    """
    model = load_model()
    features = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    prediction = model.predict(features)[0]
    probabilities = model.predict_proba(features)[0]
    confidence = float(max(probabilities))
    
    species_map = {0: "setosa", 1: "versicolor", 2: "virginica"}
    species = species_map.get(prediction, "unknown")
    
    return species, confidence


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Predict iris species from flower measurements",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py 5.1 3.5 1.4 0.2
  python cli.py --sepal-length 6.3 --sepal-width 2.5 --petal-length 5.0 --petal-width 1.9
        """
    )
    
    parser.add_argument(
        "sepal_length", type=float, nargs="?",
        help="Sepal length in cm (e.g., 5.1)"
    )
    parser.add_argument(
        "sepal_width", type=float, nargs="?",
        help="Sepal width in cm (e.g., 3.5)"
    )
    parser.add_argument(
        "petal_length", type=float, nargs="?",
        help="Petal length in cm (e.g., 1.4)"
    )
    parser.add_argument(
        "petal_width", type=float, nargs="?",
        help="Petal width in cm (e.g., 0.2)"
    )
    
    # Alternative named arguments
    parser.add_argument("--sepal-length", type=float, dest="sl", help="Sepal length")
    parser.add_argument("--sepal-width", type=float, dest="sw", help="Sepal width")
    parser.add_argument("--petal-length", type=float, dest="pl", help="Petal length")
    parser.add_argument("--petal-width", type=float, dest="pw", help="Petal width")
    
    parser.add_argument("--json", action="store_true", help="Output in JSON format")
    
    args = parser.parse_args()
    
    # Get values from positional or named arguments
    sepal_length = args.sepal_length if args.sepal_length is not None else args.sl
    sepal_width = args.sepal_width if args.sepal_width is not None else args.sw
    petal_length = args.petal_length if args.petal_length is not None else args.pl
    petal_width = args.petal_width if args.petal_width is not None else args.pw
    
    # Validate all required values
    if None in [sepal_length, sepal_width, petal_length, petal_width]:
        parser.error("All four measurements are required")
    
    # Validate ranges
    if sepal_length <= 0 or sepal_width <= 0 or petal_length <= 0 or petal_width <= 0:
        print("Error: All measurements must be positive numbers", file=sys.stderr)
        sys.exit(1)
    
    try:
        species, confidence = predict_species(sepal_length, sepal_width, petal_length, petal_width)
        
        if args.json:
            import json
            result = {
                "species": species,
                "confidence": confidence,
                "measurements": {
                    "sepal_length": sepal_length,
                    "sepal_width": sepal_width,
                    "petal_length": petal_length,
                    "petal_width": petal_width
                }
            }
            print(json.dumps(result, indent=2))
        else:
            print(f"Predicted Species: {species}")
            print(f"Confidence: {confidence:.2%}")
    
    except Exception as e:
        print(f"Error making prediction: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()