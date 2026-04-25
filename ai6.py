def expert_system():
    print("=== Information Management Expert System ===")
    print("Answer the following questions:\n")
    data_size = input("Data size (small/medium/large): ").lower() # Collect user inputs
    sensitivity = input("Data sensitivity (low/high): ").lower()
    access_freq = input("Access frequency (low/high): ").lower()
    budget = input("Budget (low/high): ").lower()
    print("\n--- Expert Recommendations ---")
    if data_size == "large": # Rule 1: Storage decision
        print("• Use Cloud Storage or Distributed Databases (e.g., Hadoop, AWS S3)")
    elif data_size == "medium":
        print("• Use Relational Databases (e.g., MySQL, PostgreSQL)")
    else:
        print("• Use Local Storage or Simple File Systems")
    if sensitivity == "high": # Rule 2: Security decision
        print("• Apply Encryption and Access Control")
        print("• Use Multi-factor Authentication")
    else:
        print("• Basic security measures are sufficient")
    if access_freq == "high": # Rule 3: Access optimization
        print("• Use Indexing and Caching techniques")
    else:
        print("• Standard retrieval methods are fine")
    if data_size == "large" and budget == "low": # Rule 4: Backup strategy
        print("• Use Incremental Backups to reduce cost")
    else:
        print("• Use Regular Full Backups")
    if budget == "low": # Rule 5: Budget constraint
        print("• Prefer Open-source tools and local infrastructure")
    else:
        print("• Consider Premium Cloud Services for scalability")
    print("\nSystem: Recommendations generated successfully.")
expert_system()



# import streamlit as st

# st.title("Information Management Expert System")

# data_size = st.selectbox("Data Size", ["small", "medium", "large"])
# sensitivity = st.selectbox("Data Sensitivity", ["low", "high"])
# access_freq = st.selectbox("Access Frequency", ["low", "high"])
# budget = st.selectbox("Budget", ["low", "high"])

# if st.button("Get Recommendation"):

#     st.subheader("Recommendations")

#     if data_size == "large":
#         st.write("• Use Cloud Storage or Distributed Databases")
#     elif data_size == "medium":
#         st.write("• Use Relational Databases")
#     else:
#         st.write("• Use Local Storage")

#     if sensitivity == "high":
#         st.write("• Apply Encryption and Access Control")
#         st.write("• Use Multi-factor Authentication")
#     else:
#         st.write("• Basic security is sufficient")

#     if access_freq == "high":
#         st.write("• Use Indexing and Caching techniques")
#     else:
#         st.write("• Standard retrieval methods are fine")

#     if data_size == "large" and budget == "low":
#         st.write("• Use Incremental Backups")
#     else:
#         st.write("• Use Regular Full Backups")

#     if budget == "low":
#         st.write("• Prefer Open-source tools")
#     else:
#         st.write("• Consider Premium Cloud Services")


# pip install streamlit
# streamlit run chatbot.py
