"""Main CLI module for function calling system."""

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Any, List

from src.types import FunctionDef, FunctionCallResult
from src.function_calling import FunctionCallingEngine

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class FunctionCallingCLI:
    """Command-line interface for function calling."""

    def __init__(self) -> None:
        """Initialize the CLI."""
        self.engine: FunctionCallingEngine | None = None
        self.llm_model: Any = None

    def load_functions(self, functions_file: str) -> List[FunctionDef]:
        """Load function definitions from JSON file.

        Args:
            functions_file: Path to functions definition file.

        Returns:
            List of FunctionDef objects.

        Raises:
            FileNotFoundError: If file not found.
            json.JSONDecodeError: If JSON is invalid.
            ValueError: If structure is invalid.
        """
        try:
            with open(functions_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            if not isinstance(data, list):
                msg = "Functions file must contain a JSON array"
                raise ValueError(msg)

            functions: List[FunctionDef] = []
            for item in data:
                try:
                    func = FunctionDef(**item)
                    functions.append(func)
                except Exception as e:
                    raise ValueError(f"Invalid function definition: {e}")

            logger.info(f"Loaded {len(functions)} function definitions")
            return functions

        except FileNotFoundError:
            msg = f"Functions file not found: {functions_file}"
            raise FileNotFoundError(msg)
        except json.JSONDecodeError as e:
            msg = f"Invalid JSON in functions file: {e.msg}"
            raise json.JSONDecodeError(msg, e.doc, e.pos)

    def load_prompts(self, input_file: str) -> List[str]:
        """Load prompts from JSON file.

        Args:
            input_file: Path to input prompts file.

        Returns:
            List of prompt strings.

        Raises:
            FileNotFoundError: If file not found.
            json.JSONDecodeError: If JSON is invalid.
            ValueError: If structure is invalid.
        """
        try:
            with open(input_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            if not isinstance(data, list):
                raise ValueError("Input file must contain a JSON array")

            prompts: List[str] = []
            for item in data:
                if isinstance(item, dict) and "prompt" in item:
                    prompts.append(item["prompt"])
                elif isinstance(item, str):
                    prompts.append(item)
                else:
                    raise ValueError(f"Invalid prompt format: {item}")

            logger.info(f"Loaded {len(prompts)} prompts")
            return prompts

        except FileNotFoundError:
            raise FileNotFoundError(f"Input file not found: {input_file}")
        except json.JSONDecodeError as e:
            msg = f"Invalid JSON in input file: {e.msg}"
            raise json.JSONDecodeError(msg, e.doc, e.pos)

    def initialize_llm(self, model_name: str = "Qwen/Qwen3-0.6B") -> None:
        """Initialize the LLM model.

        Args:
            model_name: Name of the model to load.

        Raises:
            RuntimeError: If model initialization fails.
        """
        try:
            # Import llm_sdk
            import sys
            from pathlib import Path

            # Add parent to path for llm_sdk import
            sys.path.insert(0, str(Path(__file__).parent.parent))

            from llm_sdk import Small_LLM_Model

            logger.info(f"Loading model: {model_name}")
            self.llm_model = Small_LLM_Model(model_name=model_name)
            logger.info("Model loaded successfully")

        except Exception as e:
            raise RuntimeError(f"Failed to initialize LLM: {e}")

    def process_prompts(
        self,
        prompts: List[str],
        output_file: str
    ) -> List[FunctionCallResult]:
        """Process all prompts and generate function calls.

        Args:
            prompts: List of prompts to process.
            output_file: Path to output file.

        Returns:
            List of FunctionCallResult objects.

        Raises:
            RuntimeError: If processing fails.
        """
        if not self.engine or not self.llm_model:
            raise RuntimeError("Engine or LLM not initialized")

        results: List[FunctionCallResult] = []

        for i, prompt in enumerate(prompts, 1):
            try:
                msg = f"Processing prompt {i}/{len(prompts)}: {prompt[:50]}..."
                logger.info(msg)
                result = self.engine.process_prompt(prompt, self.llm_model)
                results.append(result)

            except Exception as e:
                logger.error(f"Error processing prompt: {e}")
                # Add error result
                results.append(
                    FunctionCallResult(
                        prompt=prompt,
                        name="",
                        parameters={}
                    )
                )

        # Save results
        self._save_results(results, output_file)
        return results

    def _save_results(
        self,
        results: List[FunctionCallResult],
        output_file: str
    ) -> None:
        """Save results to JSON file.

        Args:
            results: List of FunctionCallResult objects.
            output_file: Path to output file.
        """
        try:
            output_path = Path(output_file)
            output_path.parent.mkdir(parents=True, exist_ok=True)

            output_data = [
                {
                    "prompt": result.prompt,
                    "name": result.name,
                    "parameters": result.parameters
                }
                for result in results
            ]

            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(output_data, f, indent=2, ensure_ascii=False)

            logger.info(f"Results saved to {output_file}")

        except Exception as e:
            logger.error(f"Failed to save results: {e}")
            raise

    def run(
        self,
        functions_file: str | None = None,
        input_file: str | None = None,
        output_file: str | None = None
    ) -> None:
        """Run the function calling pipeline.

        Args:
            functions_file: Path to functions definition file.
            input_file: Path to input prompts file.
            output_file: Path to output results file.
        """
        # Use defaults if not provided
        if functions_file is None:
            functions_file = "data/input/functions_definition.json"
        if input_file is None:
            input_file = "data/input/function_calling_tests.json"
        if output_file is None:
            output_file = "data/output/function_calling_results.json"

        try:
            # Load functions and prompts
            logger.info("Loading configuration...")
            functions = self.load_functions(functions_file)
            prompts = self.load_prompts(input_file)

            # Initialize engine
            self.engine = FunctionCallingEngine(functions)

            # Initialize LLM
            self.initialize_llm()

            # Process prompts
            logger.info("Processing prompts...")
            results = self.process_prompts(prompts, output_file)

            # Print summary
            successful = sum(1 for r in results if r.name)
            total = len(results)
            msg = f"Processing complete: {successful}/{total} successful"
            logger.info(msg)

        except FileNotFoundError as e:
            logger.error(f"File error: {e}")
            sys.exit(1)
        except json.JSONDecodeError as e:
            logger.error(f"JSON parsing error: {e}")
            sys.exit(1)
        except ValueError as e:
            logger.error(f"Validation error: {e}")
            sys.exit(1)
        except RuntimeError as e:
            logger.error(f"Runtime error: {e}")
            sys.exit(1)
        except Exception as e:
            logger.error(f"Unexpected error: {e}", exc_info=True)
            sys.exit(1)


def main() -> None:
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        description=("Function calling system for LLMs with "
                     "constrained decoding")
    )

    parser.add_argument(
        "--functions_definition",
        type=str,
        default="data/input/functions_definition.json",
        help="Path to function definitions file"
    )

    parser.add_argument(
        "--input",
        type=str,
        default="data/input/function_calling_tests.json",
        help="Path to input prompts file"
    )

    parser.add_argument(
        "--output",
        type=str,
        default="data/output/function_calling_results.json",
        help="Path to output results file"
    )

    args = parser.parse_args()

    cli = FunctionCallingCLI()
    cli.run(
        functions_file=args.functions_definition,
        input_file=args.input,
        output_file=args.output
    )


if __name__ == "__main__":
    main()
