import gradio as gr

# Function 1: Add two numbers
def add_numbers(num1, num2):
    """
    Function to add two numbers
    
    Parameters:
    num1 (float): First number
    num2 (float): Second number
    
    Returns:
    float: Sum of num1 and num2
    """
    result = num1 + num2
    return f"Sum of {num1} and {num2} is {result}"

# Function 2: Multiply two numbers
def multiply_numbers(num1, num2):
    """
    Function to multiply two numbers
    
    Parameters:
    num1 (float): First number
    num2 (float): Second number
    
    Returns:
    float: Product of num1 and num2
    """
    result = num1 * num2
    return f"Product of {num1} and {num2} is {result}"


# Create Gradio Interface with Tabs
with gr.Blocks() as demo:
    gr.Markdown("# Simple Calculator with Two Functions")
    
    with gr.Tabs():
        # Tab 1: Addition
        with gr.TabItem("Addition"):
            gr.Markdown("### Add Two Numbers")
            with gr.Row():
                num1_add = gr.Number(label="Number 1", value=0)
                num2_add = gr.Number(label="Number 2", value=0)
            
            result_add = gr.Textbox(label="Result", interactive=False)
            btn_add = gr.Button("Add")
            btn_add.click(fn=add_numbers, inputs=[num1_add, num2_add], outputs=result_add)
        
        # Tab 2: Multiplication
        with gr.TabItem("Multiplication"):
            gr.Markdown("### Multiply Two Numbers")
            with gr.Row():
                num1_mult = gr.Number(label="Number 1", value=0)
                num2_mult = gr.Number(label="Number 2", value=0)
            
            result_mult = gr.Textbox(label="Result", interactive=False)
            btn_mult = gr.Button("Multiply")
            btn_mult.click(fn=multiply_numbers, inputs=[num1_mult, num2_mult], outputs=result_mult)


# Launch the Gradio interface
if __name__ == "__main__":
    demo.launch()
