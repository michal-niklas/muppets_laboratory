unit Kata;

interface
  
type
  TDuration = array [0..2] of Int64;
  
const
  invalidDuration: TDuration = (-1, -1, -1);
  
function Race(v1, v2, g: Int64): TDuration;

implementation

uses Math;


function secs_to_hms(s0: int64): TDuration;
var
  h, m, s: Int64;
begin
  h := 0;
  m := 0;
  s := s0;
  if s > 59 then begin
			m := s div 60;
			s := s mod 60;
		end;
		if m > 59 then begin
			h := m div 60;
			m := m mod 60;
    end;
  result[0] := h;
  result[1] := m;
  result[2] := s;
end;


function Race(v1, v2, g: Int64): TDuration;
begin
  if v1 >= v2 then 
    Result := invalidDuration
  else
    Result := secs_to_hms(Math.floor(3600.0  * g / (v2 - v1)));
end;

end.
