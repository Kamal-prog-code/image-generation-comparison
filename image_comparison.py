"""
Image Comparison and Analysis Tool
Compares generated images and creates visualization
"""

import os
import json
from PIL import Image, ImageDraw, ImageFont
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from datetime import datetime
from typing import List, Dict, Optional
import numpy as np


class ImageComparator:
    """Compare and analyze generated images"""

    def __init__(self, results_file: Optional[str] = None):
        self.results_file = results_file
        self.results_data = None

        if results_file and os.path.exists(results_file):
            with open(results_file, 'r') as f:
                self.results_data = json.load(f)

    def load_latest_results(self):
        """Load the most recent results file"""
        results_dir = "results"
        if not os.path.exists(results_dir):
            print("No results directory found")
            return False

        result_files = [f for f in os.listdir(results_dir) if f.endswith('.json')]
        if not result_files:
            print("No results files found")
            return False

        # Get most recent file
        latest_file = max(result_files, key=lambda x: os.path.getctime(os.path.join(results_dir, x)))
        self.results_file = os.path.join(results_dir, latest_file)

        with open(self.results_file, 'r') as f:
            self.results_data = json.load(f)

        print(f"Loaded results from: {self.results_file}")
        return True

    def create_comparison_grid(self, prompt_index: int = 0, output_file: Optional[str] = None):
        """Create a comparison grid for a specific prompt"""
        if not self.results_data:
            print("No results data loaded")
            return

        if prompt_index >= len(self.results_data['prompts']):
            print(f"Invalid prompt index: {prompt_index}")
            return

        prompt_data = self.results_data['prompts'][prompt_index]
        prompt = prompt_data['prompt']
        images_dict = prompt_data['images']

        # Filter out None values (failed generations)
        valid_images = {k: v for k, v in images_dict.items() if v and os.path.exists(v)}

        if not valid_images:
            print(f"No valid images found for prompt: {prompt}")
            return

        # Create figure
        num_images = len(valid_images)
        fig = plt.figure(figsize=(5 * num_images, 6))
        gs = gridspec.GridSpec(2, num_images, height_ratios=[10, 1], hspace=0.3)

        fig.suptitle(f'Prompt: "{prompt}"', fontsize=14, fontweight='bold', wrap=True)

        # Plot images
        for idx, (service_name, filepath) in enumerate(valid_images.items()):
            try:
                img = Image.open(filepath)

                ax = plt.subplot(gs[0, idx])
                ax.imshow(img)
                ax.axis('off')
                ax.set_title(service_name.replace('_', ' ').title(), fontsize=12, pad=10)

                # Add image info
                ax_info = plt.subplot(gs[1, idx])
                ax_info.axis('off')
                info_text = f"Size: {img.size[0]}x{img.size[1]}\nFormat: {img.format}"
                ax_info.text(0.5, 0.5, info_text, ha='center', va='center',
                           fontsize=9, family='monospace')

            except Exception as e:
                print(f"Error loading image {filepath}: {e}")

        plt.tight_layout()

        # Save figure
        if not output_file:
            os.makedirs("comparisons", exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"comparisons/comparison_{timestamp}.png"

        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"✓ Comparison saved to: {output_file}")
        plt.close()

        return output_file

    def create_all_comparisons(self):
        """Create comparison grids for all prompts"""
        if not self.results_data:
            print("No results data loaded")
            return

        output_files = []
        for idx in range(len(self.results_data['prompts'])):
            output_file = self.create_comparison_grid(idx)
            if output_file:
                output_files.append(output_file)

        return output_files

    def create_master_comparison(self, output_file: Optional[str] = None):
        """Create a master comparison showing all prompts and services"""
        if not self.results_data:
            print("No results data loaded")
            return

        prompts_data = self.results_data['prompts']

        # Collect all service names
        all_services = set()
        for prompt_data in prompts_data:
            all_services.update(prompt_data['images'].keys())

        services = sorted(list(all_services))
        num_prompts = len(prompts_data)
        num_services = len(services)

        if num_prompts == 0 or num_services == 0:
            print("No valid data to create master comparison")
            return

        # Create figure
        fig = plt.figure(figsize=(4 * num_services, 3 * num_prompts))
        gs = gridspec.GridSpec(num_prompts, num_services, hspace=0.4, wspace=0.3)

        fig.suptitle('Image Generation Comparison - All Prompts and Services',
                    fontsize=16, fontweight='bold', y=0.995)

        # Plot grid
        for row, prompt_data in enumerate(prompts_data):
            prompt = prompt_data['prompt']
            images_dict = prompt_data['images']

            for col, service in enumerate(services):
                ax = plt.subplot(gs[row, col])

                # Add prompt label on first column
                if col == 0:
                    ax.text(-0.1, 0.5, f'"{prompt[:40]}..."', transform=ax.transAxes,
                           rotation=90, va='center', ha='right', fontsize=8)

                # Add service label on first row
                if row == 0:
                    ax.set_title(service.replace('_', ' ').title(), fontsize=10, pad=5)

                # Plot image if available
                filepath = images_dict.get(service)
                if filepath and os.path.exists(filepath):
                    try:
                        img = Image.open(filepath)
                        ax.imshow(img)
                    except Exception as e:
                        ax.text(0.5, 0.5, 'Error\nLoading', ha='center', va='center',
                               transform=ax.transAxes, fontsize=8, color='red')
                else:
                    ax.text(0.5, 0.5, 'Not\nGenerated', ha='center', va='center',
                           transform=ax.transAxes, fontsize=8, color='gray')

                ax.axis('off')

        plt.tight_layout()

        # Save figure
        if not output_file:
            os.makedirs("comparisons", exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"comparisons/master_comparison_{timestamp}.png"

        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"✓ Master comparison saved to: {output_file}")
        plt.close()

        return output_file

    def generate_report(self, output_file: Optional[str] = None):
        """Generate a text report of the comparison"""
        if not self.results_data:
            print("No results data loaded")
            return

        report_lines = []
        report_lines.append("=" * 80)
        report_lines.append("IMAGE GENERATION COMPARISON REPORT")
        report_lines.append("=" * 80)
        report_lines.append(f"\nGeneration Timestamp: {self.results_data['timestamp']}")
        report_lines.append(f"Total Prompts: {len(self.results_data['prompts'])}")

        # Collect statistics
        all_services = set()
        total_generated = 0
        total_failed = 0

        for prompt_data in self.results_data['prompts']:
            for service, filepath in prompt_data['images'].items():
                all_services.add(service)
                if filepath and os.path.exists(filepath):
                    total_generated += 1
                else:
                    total_failed += 1

        report_lines.append(f"\nServices Used: {', '.join(sorted(all_services))}")
        report_lines.append(f"Successfully Generated: {total_generated}")
        report_lines.append(f"Failed: {total_failed}")
        report_lines.append(f"Success Rate: {(total_generated/(total_generated+total_failed)*100):.1f}%")

        report_lines.append("\n" + "=" * 80)
        report_lines.append("DETAILED RESULTS BY PROMPT")
        report_lines.append("=" * 80)

        for idx, prompt_data in enumerate(self.results_data['prompts'], 1):
            report_lines.append(f"\n{idx}. Prompt: \"{prompt_data['prompt']}\"")
            report_lines.append("   " + "-" * 76)

            for service, filepath in sorted(prompt_data['images'].items()):
                status = "✓ Generated" if filepath and os.path.exists(filepath) else "✗ Failed"
                report_lines.append(f"   {service:20s}: {status}")
                if filepath and os.path.exists(filepath):
                    try:
                        img = Image.open(filepath)
                        report_lines.append(f"   {' '*20}  Size: {img.size[0]}x{img.size[1]}, File: {os.path.basename(filepath)}")
                    except:
                        pass

        report_lines.append("\n" + "=" * 80)

        report_text = "\n".join(report_lines)
        print(report_text)

        # Save report
        if not output_file:
            os.makedirs("results", exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_file = f"results/comparison_report_{timestamp}.txt"

        with open(output_file, 'w') as f:
            f.write(report_text)

        print(f"\n✓ Report saved to: {output_file}")
        return output_file


def main():
    """Main execution function"""
    print("=" * 60)
    print("Image Comparison Tool")
    print("=" * 60)

    comparator = ImageComparator()

    # Load latest results
    if not comparator.load_latest_results():
        print("No results to compare. Run image_generator.py first.")
        return

    print("\nGenerating comparisons...\n")

    # Generate report
    comparator.generate_report()

    # Create individual comparisons
    print("\nCreating individual comparisons...")
    comparator.create_all_comparisons()

    # Create master comparison
    print("\nCreating master comparison...")
    comparator.create_master_comparison()

    print("\n" + "=" * 60)
    print("Comparison Complete!")
    print("=" * 60)
    print("Check the 'comparisons' directory for visual comparisons")
    print("Check the 'results' directory for text reports")


if __name__ == "__main__":
    main()
