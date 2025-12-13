import globals as g

def quantum():    
    g.h_pressed = True
    g.superporition = True
    match g.state:
        case "|0>":
            g.state == "|+>"
        case "|+>":
            g.state == "|0>"
        case "|->":
            g.state == "|1>" 
        case _: #"|1>"
            g.state == "|->" 
    return

def classical():
    g.x_pressed = False
    g.superporition = False
    return