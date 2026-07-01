import gradio as gr
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression

# Charger le dataset Iris
iris = load_iris()
X, y = iris.data, iris.target
model = LogisticRegression(max_iter=200).fit(X, y)

# Fonction de prédiction
def predict(sepal_length, sepal_width, petal_length, petal_width):
    prediction = model.predict([[sepal_length, sepal_width, petal_length, petal_width]])
    classes = iris.target_names
    return classes[prediction[0]]

# Fonction pour visualiser le dataset
def plot_dataset():
    fig, ax = plt.subplots()
    scatter = ax.scatter(X[:, 0], X[:, 2], c=y, cmap="viridis", alpha=0.7)
    ax.set_xlabel("Sepal length (cm)")
    ax.set_ylabel("Petal length (cm)")
    legend1 = ax.legend(*scatter.legend_elements(), title="Classes")
    ax.add_artist(legend1)
    return fig

# Interface Gradio avec deux onglets
with gr.Blocks() as demo:
    gr.Markdown("## 🌸 Classification des fleurs Iris")
    
    with gr.Tab("Prédiction"):
        sepal_length = gr.Number(label="Sepal length (cm)")
        sepal_width = gr.Number(label="Sepal width (cm)")
        petal_length = gr.Number(label="Petal length (cm)")
        petal_width = gr.Number(label="Petal width (cm)")
        output = gr.Textbox(label="Espèce prédite")
        btn = gr.Button("Prédire")
        btn.click(predict, [sepal_length, sepal_width, petal_length, petal_width], output)
    
    with gr.Tab("Visualisation"):
        plot_btn = gr.Button("Afficher le nuage de points")
        plot_output = gr.Plot()
        plot_btn.click(plot_dataset, None, plot_output)

demo.launch()
fig = plot_dataset()
fig.savefig("iris_scatter.png")


