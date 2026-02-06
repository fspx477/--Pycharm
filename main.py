import flet as fl

def main(page:fl.Page):
    page.title="калькулятор"
    input1=fl.TextField(label="Поле ввода")
    input2=fl.TextField(label="Поле ввода")
    result=fl.Text("0")
    def sum(_):
        try:
            result.value=int(input1.value)+int(input2.value)

        except Exception as e:
            result.value=str(e)
    button1=fl.Button("Сложить",on_click=sum)
    row=fl.Row([input1,input2])

    def multiplication(_):
        try:
            result.value = int(input1.value)*int(input2.value)

        except Exception as e:
            result.value=str(e)

    button2=fl.Button("Умножить", on_click=multiplication)
    row = fl.Row([input1, input2])

    page.add(
        row,result,button1,button2
    )



fl.run(main)

