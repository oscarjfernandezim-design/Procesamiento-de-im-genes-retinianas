from preprocessed.preprocessed import preprocess_folder
from edges.retina_edge_operators import detect_edges_folder
from frequency.frequency_analysis import analyze_frequency_folder
from morphology.morphology_analysis import analyze_morphology_folder
from reporting.final_report import write_final_report
from reporting.image_report import write_image_report


def main():
    preprocess_results = preprocess_folder(source_folder="data", output_folder="preprocessed")
    frequency_results = analyze_frequency_folder(input_folder="preprocessed", output_folder="frequency", radius=40)
    morphology_results = analyze_morphology_folder(
        input_folder="preprocessed",
        output_root="morphology",
        report_path="reports\\analisis_morfologico.md",
        radius=6,
    )
    edge_results = detect_edges_folder(input_folder="preprocessed", output_base="edges")
    write_final_report(
        report_path="reports\\reporte_final.md",
        source_folder="data",
        preprocess_results=preprocess_results,
        frequency_results=frequency_results,
        morphology_results=morphology_results,
        edge_results=edge_results,
    )
    write_image_report(
        report_path="reports\\reporte_imagen_representativa.md",
        source_folder="data",
        preprocess_results=preprocess_results,
        frequency_results=frequency_results,
        morphology_results=morphology_results,
        edge_results=edge_results,
    )


if __name__ == "__main__":
    main()
