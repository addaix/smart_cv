"Streamlit interface for the CV processing"

# streamlit interface
try:
    import streamlit as st
except ImportError as error:  # an optional dependency: say what to do, on use
    raise ImportError(
        "smart_cv.st_interface is a Streamlit app and needs streamlit "
        "(install the `app` extra, or streamlit itself), then run it with: "
        "streamlit run smart_cv/st_interface.py"
    ) from error
from smart_cv import cv_content, fill_template, mall, dag_pipeline
from raglab_bak.retrieval.lib_alexis import extension_based_decoding
from meshed import DAG
from smart_cv.base import mall


print("Avaible CVs in the app: ", list(mall.cvs))
funcs = [cv_content, fill_template]


st.title("DT generation app")
st.write("This app is used to process your CVs and generate the corresponding DTs.")

# upload CVs
st.write("Upload the CVs")
uploaded_file = st.file_uploader(
    "Choose a file", accept_multiple_files=False, type=["pdf", "docx"]
)
# parameters for the CVs processing
# help information
st.sidebar.write("Set the parameters for the DT processing")
api_key = st.sidebar.text_input("OpenAI API key", "", type="password")
language = st.sidebar.selectbox(
    "Choose the language: 'automatique' write the DT in the same language than the CV",
    ["automatique", "french", "english"],
)
dag = dag_pipeline["_mk_parser":"fill_template"]
temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.0)
chunk_overlap = st.sidebar.slider("Chunk overlap", 0, 300, 50)

if uploaded_file is not None:
    bytes_data = uploaded_file.read()
    filename = uploaded_file.name
    name_of_cv = filename.split(".")[0]
    text = extension_based_decoding(filename, bytes_data)

    print(temperature, chunk_overlap)
    # process the CVs
    if st.button("Process CVs"):
        if not api_key:
            st.info("Please add your OpenAI API key to continue.")
            st.stop()
        st.write("Processing...")
        filepath = dag(
            text,
            language=language,
            cv_name=name_of_cv,
            temperature=temperature,
            chunk_overlap=chunk_overlap,
            api_key=api_key,
        )
        print("The filled CV is saved at: ", filepath)
        # dowload a file with given filepath

        save_name = name_of_cv + "_filled.docx"
        st.write(f"Download the filled CV: {save_name}")
        st.download_button(
            label="Download",
            data=open(filepath, "rb").read(),
            file_name=save_name,
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        )
