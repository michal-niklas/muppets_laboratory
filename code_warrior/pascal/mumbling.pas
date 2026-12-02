unit Kata;

interface

function Accum (s: string): string;

implementation

uses
  SysUtils;

function MultiplyLetter(c: char; n: integer): string;
var
  i: integer;
  lc: char;
begin
  lc := LowerCase(c);
  result := UpperCase(c);
  for i := 1 to n - 1 do begin
    result := result + lc;
  end;
end;


function Accum (s: string): string;
var
  i: integer;
begin
  result := '';
  for i := 1 to Length(s) do begin
    if (Length(result) > 0) then
      result := result + '-';
    result := result + MultiplyLetter(s[i], i);
  end;
end;

end.
