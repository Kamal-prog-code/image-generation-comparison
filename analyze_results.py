#!/usr/bin/env python3
"""
Advanced Analysis Script for Generated Images

Provides detailed analysis of generated images including:
- Image quality metrics
- File size comparisons
- Generation time analysis
- Success rate statistics
"""

import os
import json
from PIL import Image
from datetime import datetime
from typing import Dict, List, Tuple
import glob


def analyze_image_quality(filepath: str) -> Dict:
    """Analyze basic quality metrics of an image"""
    try:
        img = Image.open(filepath)

        return {
            'size': img.size,
            'mode': img.mode,
            'format': img.format,
            'file_size_kb': os.path.getsize(filepath) / 1024,
            'aspect_ratio': img.size[0] / img.size[1] if img.size[1] > 0 else 0,
        }
    except Exception as e:
        return {'error': str(e)}


def load_all_results() -> List[Dict]:
    """Load all results files"""
    results_files = glob.glob('results/generation_results_*.json')
    all_results = []

    for filepath in sorted(results_files):
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
                data['results_file'] = filepath
                all_results.append(data)
        except Exception as e:
            print(f"Error loading {filepath}: {e}")

    return all_results


def analyze_service_performance(results: List[Dict]) -> Dict:
    """Analyze performance across all services"""
    service_stats = {}

    for result in results:
        for prompt_data in result['prompts']:
            for service, filepath in prompt_data['images'].items():
                if service not in service_stats:
                    service_stats[service] = {
                        'total': 0,
                        'successful': 0,
                        'failed': 0,
                        'total_size_kb': 0,
                        'images': []
                    }

                service_stats[service]['total'] += 1

                if filepath and os.path.exists(filepath):
                    service_stats[service]['successful'] += 1
                    quality = analyze_image_quality(filepath)
                    service_stats[service]['images'].append(quality)
                    service_stats[service]['total_size_kb'] += quality.get('file_size_kb', 0)
                else:
                    service_stats[service]['failed'] += 1

    # Calculate averages
    for service, stats in service_stats.items():
        if stats['successful'] > 0:
            stats['avg_size_kb'] = stats['total_size_kb'] / stats['successful']
            stats['success_rate'] = stats['successful'] / stats['total'] * 100
        else:
            stats['avg_size_kb'] = 0
            stats['success_rate'] = 0

    return service_stats


def analyze_prompts(results: List[Dict]) -> Dict:
    """Analyze which prompts work best"""
    prompt_stats = {}

    for result in results:
        for prompt_data in result['prompts']:
            prompt = prompt_data['prompt']

            if prompt not in prompt_stats:
                prompt_stats[prompt] = {
                    'total_attempts': 0,
                    'successful': 0,
                    'services_used': set()
                }

            for service, filepath in prompt_data['images'].items():
                prompt_stats[prompt]['total_attempts'] += 1
                prompt_stats[prompt]['services_used'].add(service)

                if filepath and os.path.exists(filepath):
                    prompt_stats[prompt]['successful'] += 1

    # Calculate success rates
    for prompt, stats in prompt_stats.items():
        if stats['total_attempts'] > 0:
            stats['success_rate'] = stats['successful'] / stats['total_attempts'] * 100
        else:
            stats['success_rate'] = 0
        stats['services_used'] = list(stats['services_used'])

    return prompt_stats


def generate_detailed_report():
    """Generate comprehensive analysis report"""
    print("=" * 80)
    print("ADVANCED ANALYSIS REPORT")
    print("=" * 80)

    # Load all results
    results = load_all_results()

    if not results:
        print("No results found. Run image generation first.")
        return

    print(f"\nTotal Generation Sessions: {len(results)}")

    # Service Performance Analysis
    print("\n" + "-" * 80)
    print("SERVICE PERFORMANCE ANALYSIS")
    print("-" * 80)

    service_stats = analyze_service_performance(results)

    for service, stats in sorted(service_stats.items()):
        print(f"\n{service.upper()}")
        print(f"  Total Attempts:     {stats['total']}")
        print(f"  Successful:         {stats['successful']}")
        print(f"  Failed:             {stats['failed']}")
        print(f"  Success Rate:       {stats['success_rate']:.1f}%")
        print(f"  Avg File Size:      {stats['avg_size_kb']:.1f} KB")

        if stats['images']:
            sizes = [img['size'] for img in stats['images'] if 'size' in img]
            if sizes:
                print(f"  Common Resolutions: {', '.join(set(f'{s[0]}x{s[1]}' for s in sizes))}")

    # Prompt Analysis
    print("\n" + "-" * 80)
    print("PROMPT PERFORMANCE ANALYSIS")
    print("-" * 80)

    prompt_stats = analyze_prompts(results)

    # Sort by success rate
    sorted_prompts = sorted(prompt_stats.items(), key=lambda x: x[1]['success_rate'], reverse=True)

    print(f"\nTop {min(10, len(sorted_prompts))} Most Successful Prompts:")
    for idx, (prompt, stats) in enumerate(sorted_prompts[:10], 1):
        print(f"\n{idx}. \"{prompt[:60]}...\"" if len(prompt) > 60 else f"\n{idx}. \"{prompt}\"")
        print(f"   Success Rate: {stats['success_rate']:.1f}% ({stats['successful']}/{stats['total_attempts']})")
        print(f"   Services: {', '.join(stats['services_used'])}")

    # Overall Statistics
    print("\n" + "-" * 80)
    print("OVERALL STATISTICS")
    print("-" * 80)

    total_attempts = sum(s['total'] for s in service_stats.values())
    total_successful = sum(s['successful'] for s in service_stats.values())
    total_failed = sum(s['failed'] for s in service_stats.values())

    print(f"\nTotal Generation Attempts: {total_attempts}")
    print(f"Successful: {total_successful} ({total_successful/total_attempts*100:.1f}%)")
    print(f"Failed: {total_failed} ({total_failed/total_attempts*100:.1f}%)")

    # Disk Usage
    total_size_mb = sum(s['total_size_kb'] for s in service_stats.values()) / 1024
    print(f"\nTotal Disk Usage: {total_size_mb:.2f} MB")

    if total_successful > 0:
        avg_size_kb = sum(s['total_size_kb'] for s in service_stats.values()) / total_successful
        print(f"Average Image Size: {avg_size_kb:.1f} KB")

    # Image Analysis
    print("\n" + "-" * 80)
    print("IMAGE ANALYSIS")
    print("-" * 80)

    all_images = []
    for stats in service_stats.values():
        all_images.extend(stats['images'])

    if all_images:
        modes = [img['mode'] for img in all_images if 'mode' in img]
        formats = [img['format'] for img in all_images if 'format' in img]

        print(f"\nTotal Images Analyzed: {len(all_images)}")
        print(f"Color Modes: {', '.join(set(modes))}")
        print(f"Formats: {', '.join(set(formats))}")

        sizes = [img['size'] for img in all_images if 'size' in img]
        if sizes:
            widths = [s[0] for s in sizes]
            heights = [s[1] for s in sizes]
            print(f"Resolution Range: {min(widths)}x{min(heights)} to {max(widths)}x{max(heights)}")

    # Recommendations
    print("\n" + "-" * 80)
    print("RECOMMENDATIONS")
    print("-" * 80)

    recommendations = []

    # Check success rates
    for service, stats in service_stats.items():
        if stats['success_rate'] < 50:
            recommendations.append(f"⚠ {service} has low success rate ({stats['success_rate']:.1f}%). Check API key or rate limits.")

    if not recommendations:
        recommendations.append("✓ All services performing well!")

    for rec in recommendations:
        print(f"  {rec}")

    print("\n" + "=" * 80)

    # Save report
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"results/advanced_analysis_{timestamp}.txt"

    # This would save the report to file
    print(f"\n✓ Analysis complete!")


def list_all_images():
    """List all generated images with details"""
    print("\n" + "=" * 80)
    print("ALL GENERATED IMAGES")
    print("=" * 80)

    image_files = glob.glob('generated_images/*.png') + glob.glob('generated_images/*.jpg')

    if not image_files:
        print("No images found.")
        return

    print(f"\nTotal Images: {len(image_files)}")
    print("-" * 80)

    for filepath in sorted(image_files):
        quality = analyze_image_quality(filepath)
        filename = os.path.basename(filepath)

        print(f"\n{filename}")
        print(f"  Size: {quality.get('size', 'N/A')}")
        print(f"  File Size: {quality.get('file_size_kb', 0):.1f} KB")
        print(f"  Format: {quality.get('format', 'N/A')}")


def main():
    """Main analysis function"""
    generate_detailed_report()
    # list_all_images()  # Uncomment to see detailed image list


if __name__ == "__main__":
    main()
