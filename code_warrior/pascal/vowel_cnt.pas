unit Kata;

interface

function GetCount (s: string): Integer;

implementation

function GetCount (s: string): Integer;
var
  i: integer;
begin
  Result := 0;
  for i := 1 to length(s) do
    if Pos(s[i], 'aeiou') > 0 then
      inc(Result);
end;

end.
