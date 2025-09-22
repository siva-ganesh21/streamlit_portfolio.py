import streamlit as st
from base64 import b64encode
from streamlit_option_menu import option_menu

def home():
    
    st.set_page_config(
        page_title = "sivaganesh's portfolio",
        page_icon = "🤖",
        )
    st.write(f"""
    <div  
             class = "title" style = "text-align: center;">
    <span
              style = 'font-size: 32px;'>Hello! I am Sivaganesh🤖
             </span>
    </div>
             """, unsafe_allow_html=True)
    st.markdown('<style>div.block-container{padding-top:3rem;}</style>',unsafe_allow_html=True)

    with open("court_image.jpg","rb") as img_file:
        img = "data:image/jpg;base64," + b64encode(img_file.read()).decode()
    st.write(f"""
             <div style = "display: flex; justify-content: center; margin-bottom: 20px; gap: 20px;">
             <div class = "box">
             <img src = "{img}" alt = "Sivaganesh" style = "width: 300px; height: 300px; border-radius: 50%">
             </div>
             </div>
""",unsafe_allow_html=True)
    st.write(f"""
              <div class = "subtitle" style = "text-align: center;">Graduated BSC CS </div>""",
             unsafe_allow_html=True
             )
    
    social_icons_data = {
     "LinkdIn" : ["https://www.linkedin.com/in/siva-siva-2b54a036b",
                  "https://cdn-icons-png.flaticon.com/128/3536/3536505.png"],
    "github"   : ["https://github.com/siva-ganesh21","https://cdn-icons-png.flaticon.com/128/14063/14063266.png"]
    }
    social_icons_html = [
              f"<a href='{social_icons_data[platform][0]}' target='_blank' style='margin-right: 10px;'>"
              f"<img class='social-icon' src='{social_icons_data[platform][1]}' alt='{platform}' style='width: 25px; height: 25px;'></a>"
              for platform in social_icons_data
               ]
 

     
    st.write(f"""
             <div style = "display: flex; justify-content: center; margin-bottom: 20px;">
             {''.join(social_icons_html)}
             </div>""",
             unsafe_allow_html=True)
def sidebar():
    with st.sidebar:
            data = option_menu(
            menu_title = "my portfolio",
            options = ["Home","About","Education","Skills","Projects"]
            

        )
    if data == "Home":
        home()
        st.header("Data Scientist")
    elif data == "About":
        home()
        st.write("no modulation")
    elif data == "Education":
        home()
        st.write("no modulation")
    elif data == "Skills":
        home()
        st.write("no modulation")
    elif data == "Projects":
        home()
        st.write("no modulation")
    
    




if __name__ == "__main__":
    sidebar()