# VLSI Design Internship — Task 01: Specify Logic

## 1. Purpose and source files
This is a simulated digital-controller exercise using fictional practice data. The original input files are retained unchanged in `input/`; generated deliverables are in `outputs/` and evidence is in `evidence/`.

## 2. Input fields and domain
The supplied `practice-data.csv` contains 16 records and these six fields: `case_id`, `reset`, `enable`, `input_a`, `input_b`, and `expected_output`. The data dictionary describes the identifiers and binary values; it specifies no physical units. `case_id` is preserved as text. The four logic inputs and expected output must be exactly `0` or `1`. Missing and non-binary values are rejected; they are not silently filled or coerced.

## 3. Inferred Boolean logic
The 16 supplied rows cover every binary combination. Only `reset=0, enable=1, input_a=1, input_b=1` produces output 1.

`Y = NOT reset AND enable AND input_a AND input_b`

## 4. Clock and reset assumptions
The CSV does not specify sequential timing. For this RTL specification, the following assumptions are made explicit:
- `clk` is the active clock; output updates on its rising edge.
- Reset is active-high and synchronous. When sampled high at a rising edge, `output_y` is set to 0.
- When reset is low and enable is high, `output_y` is assigned `input_a AND input_b`.
- When reset is low and enable is low, `output_y` is assigned 0 (not held).
- Inputs are assumed stable around the rising edge; no setup/hold values are supplied.

These are design assumptions, not facts supplied by the CSV. A different intended timing/reset specification would require revising the RTL.

## 5. Deliverables
- `outputs/truth_table.csv`: all 16 source combinations, expected and calculated outputs, and comparison result.
- `outputs/validation-results.csv`: three executed data-validation cases.
- `outputs/project-report.pdf`: task summary, truth table, assumptions, validation and limitations.
- `src/digital_controller.v`: synthesizable RTL.
- `src/tb_digital_controller.v`: HDL testbench covering all 16 binary combinations.
- `src/validate.py`: reproducible Python validation script.
- `evidence/validation-log.txt`: recorded commands and observed results.
- `evidence/verilog simulation pass.png`: screenshot supplied by the student showing Icarus Verilog compilation and simulation output.

## 6. Validation results
The Python validation script checks all 16 supplied records and also executes three focused cases: a valid normal record, a missing required input, and an out-of-domain value (`input_a=2`). The latter two are CSV/data-integrity checks, not HDL port simulations.

The supplied screenshot records the student's local Icarus Verilog 12.0 run. It shows successful compilation followed by:

`PASS: all 16 binary combinations matched the specified equation.`

The testbench reports normal completion with `$finish`. This HDL result is based on the supplied terminal screenshot; it is not represented as a simulation run performed in this document-generation environment.

## 7. Reproduction
Run from the `TASK1` project root.

Python data validation:

```bash
python src/validate.py
```

Icarus Verilog HDL simulation (Icarus Verilog must be installed):

```bash
iverilog -g2012 -o sim.out src/digital_controller.v src/tb_digital_controller.v
vvp sim.out
```

Expected HDL testbench message:

```text
PASS: all 16 binary combinations matched the specified equation.
```

## 8. Limitations
- The Boolean rule is inferred from 16 supplied examples; no separate formal specification is provided.
- Clock/reset behavior is assumed and documented because the source data does not define it.
- No electrical timing, propagation delay, metastability, synthesis, FPGA/ASIC implementation, or physical verification is included.
- Missing-input and non-binary cases are checked by the Python CSV validator. A 1-bit RTL input cannot represent integer value 2 as an ordinary binary input.
- Inputs are fictional practice data. No credentials or personal records are included.
