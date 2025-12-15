#!/usr/bin/env python3
"""
Main script to run complete image generation comparison
"""

import sys
import os
from image_generator import ImageGenerationComparison
from image_comparison import ImageComparator


def main():
    """Run complete comparison pipeline"""
    print("=" * 80)
    print(" " * 20 + "IMAGE GENERATION COMPARISON SUITE")
    print("=" * 80)
    print("\nThis script will:")
    print("1. Generate images using multiple AI services")
    print("2. Compare and analyze the results")
    print("3. Create visualization and reports")
    print("\n" + "=" * 80 + "\n")

    # Step 1: Generate images
    print("STEP 1: Generating Images")
    print("-" * 80)
    comparison = ImageGenerationComparison()

    # Test prompts covering various styles
    prompts = [
        "A serene mountain landscape at sunset with a crystal clear lake",
        "A futuristic cyberpunk city with neon lights and flying cars",
        "A cute robot playing with a kitten in a garden",
        "An astronaut riding a horse on Mars",
        "A magical forest with glowing mushrooms and fairy lights"
    ]

    print(f"Generating {len(prompts)} images using {len(comparison.generators)} service(s)")
    print("This may take a few minutes...\n")

    try:
        results = comparison.generate_all(prompts)
    except Exception as e:
        print(f"\n✗ Error during generation: {e}")
        print("Continuing with comparison of any generated images...")

    # Step 2: Compare and analyze
    print("\n" + "=" * 80)
    print("STEP 2: Comparing and Analyzing Results")
    print("-" * 80)

    comparator = ImageComparator()

    if not comparator.load_latest_results():
        print("✗ No results to compare")
        return 1

    try:
        # Generate report
        print("\nGenerating text report...")
        comparator.generate_report()

        # Create visual comparisons
        print("\nCreating visual comparisons...")
        comparator.create_all_comparisons()

        print("\nCreating master comparison...")
        comparator.create_master_comparison()

    except Exception as e:
        print(f"\n✗ Error during comparison: {e}")
        import traceback
        traceback.print_exc()
        return 1

    # Summary
    print("\n" + "=" * 80)
    print(" " * 30 + "COMPLETE!")
    print("=" * 80)
    print("\nGenerated files:")
    print("  • Images:      ./generated_images/")
    print("  • Results:     ./results/")
    print("  • Comparisons: ./comparisons/")
    print("\n" + "=" * 80 + "\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
