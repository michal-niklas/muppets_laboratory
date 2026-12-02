unit Kata;

interface

function Perimeter(n: Int64): Int64;

implementation

var
	FIBONACCI_ARR: array of Int64;

procedure fill_fibonacci(n: Int64);
var
	i, l0: Int64;
begin
  if FIBONACCI_ARR = nil then
    l0 := 0
  else
	  l0 := length(FIBONACCI_ARR);
	if n > l0 then begin
		SetLength(FIBONACCI_ARR, n);
		if l0 = 0 then begin
			SetLength(FIBONACCI_ARR, n);
			FIBONACCI_ARR[0] := 0;
			FIBONACCI_ARR[1] := 1;
			FIBONACCI_ARR[2] := 1;
			for i := 3 to n - 1 do
				FIBONACCI_ARR[i] := FIBONACCI_ARR[i - 2] + FIBONACCI_ARR[i - 1];
		end
		else begin
			for i := l0 to n - 1 do
				FIBONACCI_ARR[i] := FIBONACCI_ARR[i - 2] + FIBONACCI_ARR[i - 1];
		end;
	end;
end;

function Perimeter(n: Int64): Int64;
var
  i: Int64;
begin
	Result := 0;
	fill_fibonacci(n + 3);
	for i := 0 to n + 1 do
		Inc(Result, FIBONACCI_ARR[i]);
	Result := Result * 4;
end;

end.
