def calculate_percentages(counts, percentage_rules):
    """
    counts: dict of {sample: {phenotype: count}}
    percentage_rules: list of {"numerator": "...", "denominator": "..."}

    Returns:
        {sample: { "numerator/denominator": percentage_value }}
    """
    results = {}

    for sample, ph_counts in counts.items():
        sample_results = {}

        for rule in percentage_rules:
            num = rule["numerator"]
            den = rule["denominator"]

            num_count = ph_counts.get(num, 0)
            den_count = ph_counts.get(den, 0)

            if den_count == 0:
                pct = 0
            else:
                pct = (num_count / den_count) * 100

            label = f"{num} / {den}"
            sample_results[label] = pct

        results[sample] = sample_results

    return results

def calculate_roi_percentages(roi_counts, percentage_rules):
    """
    roi_counts: { sample: { ROI: { phenotype: count } } }

    Returns:
        { sample: { ROI: { "A/B": pct } } }
    """
    results = {}

    for sample, roi_dict in roi_counts.items():
        results[sample] = {}

        for roi, ph_counts in roi_dict.items():
            roi_results = {}

            for rule in percentage_rules:
                num = rule["numerator"]
                den = rule["denominator"]

                num_count = ph_counts.get(num, 0)
                den_count = ph_counts.get(den, 0)

                pct = (num_count / den_count * 100) if den_count > 0 else 0
                label = f"{num} / {den}"

                roi_results[label] = pct

            results[sample][roi] = roi_results

    return results
