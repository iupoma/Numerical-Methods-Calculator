import math
import streamlit as st

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Numerical Methods Calculator",
    page_icon="🎯",
    layout="centered"
)

# ---------------- PAGE DESIGN ----------------
st.markdown(
    """
    <style>
    html {
        scroll-behavior: smooth;
    }
    .stApp {
        background: #111315;
        color: #f5f5f5;
    }
    .block-container {
        max-width: 900px;
        padding-top: 3rem;
        padding-bottom: 3rem;
    }
    .st-key-home_section,
    .st-key-trapezoidal_weddle_section,
    .st-key-simpson_section {
        min-height: 85vh;
        padding-top: 2rem;
        padding-bottom: 2rem;
        scroll-margin-top: 2rem;
    }
    div[data-testid="stForm"] {
        border: 1px solid #3b4148;
        border-radius: 12px;
        padding: 1.2rem;
        background: #191d21;
    }
    div.stButton > button,
    div[data-testid="stFormSubmitButton"] > button {
        background: #087f8c;
        color: white;
        border: 0;
        border-radius: 8px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ---------------- COMMON FUNCTIONS ----------------
def evaluate_function(x, expression):
    allowed = {
        "x": x,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "sqrt": math.sqrt,
        "log": math.log,
        "log10": math.log10,
        "exp": math.exp,
        "pi": math.pi,
        "e": math.e,
        "abs": abs,
    }

    return float(eval(expression, {"__builtins__": {}}, allowed))


def calculate_table(expression, a, b, n):
    h = (b - a) / n
    values = []

    for i in range(n + 1):
        x = a + i * h
        y = evaluate_function(x, expression)
        values.append(y)

    return h, values


def validate_limits(a, b):
    if a >= b:
        raise ValueError(
            "Upper limit (b) must be greater than lower limit (a)."
        )


# ---------------- TRAPEZOIDAL RULE ----------------
def trapezoidal_segment(values, h, start, end):
    return h / 2 * (
        values[start]
        + values[end]
        + 2 * sum(values[start + 1:end])
    )


# ---------------- WEDDLE'S RULE ----------------
def weddle_segment(values, h, start, end):

    if (end - start) % 6 != 0:
        raise ValueError(
            "Weddle's part needs a multiple of 6 intervals."
        )

    weights = [1, 5, 1, 6, 1, 5, 1]

    total = 0.0

    for s in range(start, end, 6):
        total += sum(
            weights[j] * values[s + j]
            for j in range(7)
        )

    return (3 * h / 10) * total


# ---------------- SIMPSON'S 1/3 RULE ----------------
def simpson13_segment(values, h, start, end):

    if (end - start) % 2 != 0:
        raise ValueError(
            "Simpson's 1/3 part needs an even number of intervals."
        )

    odd_sum = sum(
        values[i]
        for i in range(start + 1, end, 2)
    )

    even_sum = sum(
        values[i]
        for i in range(start + 2, end, 2)
    )

    return (h / 3) * (
        values[start]
        + values[end]
        + 4 * odd_sum
        + 2 * even_sum
    )


# ---------------- SIMPSON'S 3/8 RULE ----------------
def simpson38_segment(values, h, start, end):

    if (end - start) % 3 != 0:
        raise ValueError(
            "Simpson's 3/8 part needs a multiple of 3 intervals."
        )

    sum_three = sum(
        values[i]
        for i in range(start + 1, end)
        if (i - start) % 3 != 0
    )

    sum_two = sum(
        values[i]
        for i in range(start + 3, end, 3)
    )

    return (3 * h / 8) * (
        values[start]
        + values[end]
        + 3 * sum_three
        + 2 * sum_two
    )


# ---------------- HOME SECTION ----------------
with st.container(key="home_section"):

    st.title("🎯 Numerical Methods Calculator")

    st.write(
        "Calculate numerical integration using "
        "different numerical methods."
    )

    st.divider()

    st.subheader("Project Members")

    st.markdown(
        """
        1. **Upoma Das Shotabdi**
        2. **Tamima Rahman Tamanna**
        """
    )

    st.divider()

    st.subheader("Available Methods")

    st.markdown(
        """
        - Trapezoidal Rule
        - Weddle's Rule
        - Simpson's 1/3 Rule
        - Simpson's 3/8 Rule
        """
    )

    st.info(
        "Scroll down to move to the next section "
        "and use each calculator."
    )


# ==================================================
# 1. TRAPEZOIDAL + WEDDLE
# ==================================================
with st.container(key="trapezoidal_weddle_section"):

    st.header("1. Trapezoidal Rule & Weddle's Rule")

    st.write(
        "First k intervals use Trapezoidal Rule "
        "and remaining intervals use Weddle's Rule."
    )

    st.markdown(
        """
        **Conditions:**
        - n must be a positive integer.
        - k must be between 1 and n-1.
        - (n-k) must be a multiple of 6.
        """
    )

    with st.form("trapezoidal_weddle_form"):

        tw_expression = st.text_input(
            "Enter function f(x)",
            value="x**2",
            key="tw_function",
            help="Example: x**2 + 2*x + 1, sin(x), sqrt(x)"
        )

        tw_a = st.number_input(
            "Lower limit (a)",
            value=1.0,
            key="tw_a"
        )

        tw_b = st.number_input(
            "Upper limit (b)",
            value=3.0,
            key="tw_b"
        )

        tw_n = st.number_input(
            "Number of subintervals (n)",
            min_value=1,
            value=12,
            step=1,
            key="tw_n"
        )

        tw_k = st.number_input(
            "First part intervals (k)",
            min_value=1,
            value=6,
            step=1,
            key="tw_k",
            help="First k intervals use Trapezoidal Rule."
        )

        tw_submit = st.form_submit_button(
            "Calculate Trapezoidal + Weddle"
        )

    if tw_submit:

        try:
            validate_limits(tw_a, tw_b)

            n = int(tw_n)
            k = int(tw_k)

            if k < 1 or k >= n:
                raise ValueError(
                    "k must be between 1 and n-1."
                )

            if (n - k) % 6 != 0:
                raise ValueError(
                    "n-k must be a multiple of 6 for Weddle's Rule."
                )

            h, values = calculate_table(
                tw_expression,
                tw_a,
                tw_b,
                n
            )

            # Part 1: Trapezoidal
            part1 = trapezoidal_segment(
                values, h, 0, k
            )

            # Part 2: Weddle
            part2 = weddle_segment(
                values, h, k, n
            )

            # Combined result
            combined = part1 + part2

            st.divider()
            st.subheader("Calculation Result")

            st.write(
                f"**Part 1: Trapezoidal ({k} intervals)**"
            )
            st.write(f"{part1:.6f}")

            st.write(
                f"**Part 2: Weddle ({n-k} intervals)**"
            )
            st.write(f"{part2:.6f}")

            st.success(
                f"Combined Result = {combined:.6f}"
            )

            st.write(f"**Step size (h):** {h:.6f}")

        except Exception as error:
            st.error(f"Could not calculate: {error}")


# ==================================================
# 2. SIMPSON'S 1/3 + SIMPSON'S 3/8
# ==================================================
with st.container(key="simpson_section"):

    st.header("2. Simpson's 1/3 Rule & Simpson's 3/8 Rule")

    st.write(
        "First k intervals use Simpson's 1/3 Rule "
        "and remaining intervals use Simpson's 3/8 Rule."
    )

    st.markdown(
        """
        **Conditions:**
        - k must be an even number.
        - k must be between 1 and n-1.
        - (n-k) must be a multiple of 3.
        """
    )

    with st.form("simpson_form"):

        simpson_expression = st.text_input(
            "Enter function f(x)",
            value="x**2",
            key="simpson_function"
        )

        simpson_a = st.number_input(
            "Lower limit (a)",
            value=1.0,
            key="simpson_a"
        )

        simpson_b = st.number_input(
            "Upper limit (b)",
            value=3.0,
            key="simpson_b"
        )

        simpson_n = st.number_input(
            "Number of subintervals (n)",
            min_value=1,
            value=12,
            step=1,
            key="simpson_n"
        )

        simpson_k = st.number_input(
            "First part intervals (k)",
            min_value=1,
            value=6,
            step=1,
            key="simpson_k",
            help="First k intervals use Simpson's 1/3 Rule."
        )

        simpson_submit = st.form_submit_button(
            "Calculate Simpson's 1/3 + 3/8"
        )

    if simpson_submit:

        try:
            validate_limits(simpson_a, simpson_b)

            n = int(simpson_n)
            k = int(simpson_k)

            if k < 1 or k >= n:
                raise ValueError(
                    "k must be between 1 and n-1."
                )

            if k % 2 != 0:
                raise ValueError(
                    "k must be an even number for Simpson's 1/3 Rule."
                )

            if (n - k) % 3 != 0:
                raise ValueError(
                    "n-k must be a multiple of 3 for Simpson's 3/8 Rule."
                )

            h, values = calculate_table(
                simpson_expression,
                simpson_a,
                simpson_b,
                n
            )

            # Part 1: Simpson's 1/3
            part1 = simpson13_segment(
                values, h, 0, k
            )

            # Part 2: Simpson's 3/8
            part2 = simpson38_segment(
                values, h, k, n
            )

            # Combined result
            combined = part1 + part2

            st.divider()
            st.subheader("Calculation Result")

            st.write(
                f"**Part 1: Simpson's 1/3 ({k} intervals)**"
            )
            st.write(f"{part1:.6f}")

            st.write(
                f"**Part 2: Simpson's 3/8 ({n-k} intervals)**"
            )
            st.write(f"{part2:.6f}")

            st.success(
                f"Combined Result = {combined:.6f}"
            )

            st.write(f"**Step size (h):** {h:.6f}")

        except Exception as error:
            st.error(f"Could not calculate: {error}")
