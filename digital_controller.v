// VLSI Design Internship - Task 01: Specify Logic
// Assumptions: active-high synchronous reset; output updates on rising clk edge.
module digital_controller (
    input  wire clk,
    input  wire reset,
    input  wire enable,
    input  wire input_a,
    input  wire input_b,
    output reg  output_y
);
    always @(posedge clk) begin
        if (reset)
            output_y <= 1'b0;
        else if (enable)
            output_y <= input_a & input_b;
        else
            output_y <= 1'b0;
    end
endmodule
