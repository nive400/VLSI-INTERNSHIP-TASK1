`timescale 1ns/1ps
module tb_digital_controller;
    reg clk = 0;
    reg reset, enable, input_a, input_b;
    wire output_y;
    integer r, e, a, b;

    digital_controller dut(.clk(clk), .reset(reset), .enable(enable),
                           .input_a(input_a), .input_b(input_b), .output_y(output_y));
    always #5 clk = ~clk;

    initial begin
        // Exercise all 16 binary input combinations at rising clock edges.
        for (r = 0; r < 2; r = r + 1)
          for (e = 0; e < 2; e = e + 1)
            for (a = 0; a < 2; a = a + 1)
              for (b = 0; b < 2; b = b + 1) begin
                @(negedge clk);
                reset = r; enable = e; input_a = a; input_b = b;
                @(posedge clk); #1;
                if (output_y !== ((!r) && e && a && b)) begin
                    $display("FAIL reset=%0d enable=%0d a=%0d b=%0d got=%0d", r,e,a,b,output_y);
                    $fatal(1);
                end
              end
        $display("PASS: all 16 binary combinations matched the specified equation.");
        $finish;
    end
endmodule
