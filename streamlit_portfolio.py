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
            options = ["Home","About","Education","Skills","Projects"],
            icons = ["bi bi-house","bi bi-file-person-fill","bi bi-journal","bi bi-pc-display","bi bi-lightbulb-fill"]
            

        )
    if data == "Home":
        home()
        st.subheader(" Aspiring Data Scientist | B.Sc.Computer Science | Batch 2025")
        st.write("Welcome to my portfolio! I am passionate about data science,"\
                 "and building intelligent solutions to solve real-world problems.")
        st.markdown("---")
    elif data == "About":
        home()
        st.subheader("About my self")
        st.write("""
                     I am currently pursuring B.Sc. Computer Science (Batch 2025)
                  with a  keen interest in Data science, Artificial Inteligence, 
                  and Machine Learning.
                     I enjoy solving problems, exploring new technologies, 
                 and turning data into meaningful insights.
                     My goal is to become a skilled AI Engineer / Data Scientist
                 in a reputed MNC.
                """)
        st.markdown("---")
    elif data == "Education":
        home()
        st.header("Education")
        st.write("""
                    B.Sc. Computer Science -Mannar Thirumalai Naicker College(2022-2025)
                    Coursework: Python,SQL
                 
                    Certifications (Data Scientist),SQL Basics
                """)
        st.markdown("---")
    elif data == "Skills":
        home()
        cols = st.columns(3)

        with cols[0]:
            st.subheader("Programming")
            st.write("-Python\n- SQL\n")
        with cols[1]:
            st.subheader("Libraries and Tools")
            st.write("- Pandas, Numpy, Streamlit, Jupyter Notebook")
        with cols[2]:
            st.subheader("Concepts")
            st.write("-Data Cleaning & Analysis\n- Data Visualization\n-" \
            " Dashboarding (power BI/Streamlit)")
            st.markdown("---")
    elif data == "Projects":
        home()
        st.header("Projects")
        st.write("Here are some of my acadamic and Personal projects:")
        st.subheader("Library Management")
        st.write("Create and Interactive dashboard using streamlit for visualizing Managements")
        st.markdown("---")
    
    




if __name__ == "__main__":

    sidebar()



