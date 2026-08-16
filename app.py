import streamlit as st

st.set_page_config(page_title="Cycling Stability Calculator", page_icon="🔁")

st.title("🔁 Supercapacitor Cycling Stability Calculator")

st.write(
    "Enter the specific capacitance at the start and after N charge-discharge "
    "cycles to calculate the capacitance retention (%) — a standard measure "
    "of how stable your electrode material is over long-term use."
)

cs_initial = st.number_input("Capacitance at cycle 1 (F/g)", min_value=0.0, value=200.0)
cs_final = st.number_input("Capacitance after N cycles (F/g)", min_value=0.0, value=180.0)
n_cycles = st.number_input("Number of cycles, N", min_value=1, value=5000, step=100)

if st.button("Calculate Retention"):
    if cs_initial > 0:
        retention = (cs_final / cs_initial) * 100
        fade = 100 - retention

        st.success(f"Capacitance retention after {int(n_cycles):,} cycles: **{retention:.1f}%**")
        st.write(f"Capacitance fade: **{fade:.1f}%**")

        if retention >= 90:
            st.info("Excellent stability — typical of a well-structured, robust electrode material.")
        elif retention >= 75:
            st.info("Good stability, comparable to many reported MOF-based electrodes.")
        else:
            st.warning("Noticeable capacitance fade — worth discussing possible structural degradation.")
    else:
        st.error("Initial capacitance must be greater than 0.")

with st.expander("📖 Formula used"):
    st.markdown(
        """
        **Capacitance retention (%) = (Cs,final / Cs,initial) × 100**

        Where Cs,initial is the specific capacitance at cycle 1, and Cs,final
        is the specific capacitance after N charge-discharge cycles.
        """
    )
