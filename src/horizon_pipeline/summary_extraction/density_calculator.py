def calculate_densities(counts_dict, area_dict):
    """
    counts_dict: { sample_name: { phenotype: count } }
    area_dict:   { sample_name: area_in_square_microns }

    Returns:
        { sample_name: { phenotype: density_per_mm2 } }
    """
    results = {}

    for sample, pheno_counts in counts_dict.items():
        area_um2 = area_dict.get(sample)

        if area_um2 is None or area_um2 == 0:
            results[sample] = {ph: None for ph in pheno_counts}
            continue

        # Convert µm² → mm²
        area_mm2 = area_um2 / 1_000_000

        results[sample] = {
            ph: count / area_mm2
            for ph, count in pheno_counts.items()
        }

    return results

def calculate_roi_densities(roi_counts, area_dict):
    """
    roi_counts: { sample: { ROI: { phenotype: count } } }
    area_dict:  { sample: area_um2 }

    Returns:
        { sample: { ROI: { phenotype: density } } }
    """
    results = {}

    for sample, roi_dict in roi_counts.items():
        area_um2 = area_dict.get(sample)

        if area_um2 is None or area_um2 == 0:
            results[sample] = {
                roi: {ph: None for ph in pheno_counts}
                for roi, pheno_counts in roi_dict.items()
            }
            continue

        area_mm2 = area_um2 / 1_000_000

        results[sample] = {
            roi: {
                ph: count / area_mm2
                for ph, count in pheno_counts.items()
            }
            for roi, pheno_counts in roi_dict.items()
        }

    return results
