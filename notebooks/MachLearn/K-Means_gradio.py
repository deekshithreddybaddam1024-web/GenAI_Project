import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import gradio as gr

def cluster_csv(file, n_clusters):
    try:
        # Load CSV
        df = pd.read_csv(file.name)

        # Take only numeric columns
        data = df.select_dtypes(include='number')

        if data.shape[1] == 0:
            return "No numeric columns found!", None

        # Fill missing values
        data = data.fillna(data.mean())

        # Scale data
        scaler = StandardScaler()
        scaled = scaler.fit_transform(data)

        # Apply KMeans
        model = KMeans(n_clusters=int(n_clusters), random_state=42)
        clusters = model.fit_predict(scaled)

        # Add cluster column
        df["Cluster"] = clusters

        # Save file
        output_file = "output.csv"
        df.to_csv(output_file, index=False)

        return df, output_file
        
    except Exception as e:
        return str(e), None


# Gradio UI
app = gr.Interface(
    fn=cluster_csv,
    inputs=[
        gr.File(label="Upload CSV"),
        gr.Slider(2, 10, value=3, label="Clusters")
    ],
    outputs=[
        gr.Dataframe(label="Result"),
        gr.File(label="Download CSV")
    ],
    title="CSV Clustering App"
)

app.launch()