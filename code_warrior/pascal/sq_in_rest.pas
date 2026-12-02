unit Kata;

interface

function SqInRect(lng, wdth: Int64): String;

implementation

uses
  SysUtils, StrUtils;

function AppendIntToStr(s: String; n: Int64): String;
begin
  result := s + ' ' + IntToStr(n)
end;


function AppendOnes(s: String; n: Int64): String;
var
  i: Int64;
begin
  result := s;
  for i := 1 to n do
    result := result + ' 1';
end;


function SqInRect(lng, wdth: Int64): String;
begin
	if lng = wdth then
		result := 'nil'
	else begin
		result := '';
		while (true) do begin
			if lng = wdth then begin
				result := AppendIntToStr(result, lng);
				break;
			end;
			if lng < wdth then begin
				result := AppendIntToStr(result, lng);
				dec(wdth, lng);
			end;
			if wdth < lng then begin
				result := AppendIntToStr(result, wdth);
				dec(lng, wdth);
			end;
			if wdth = 1 then begin
				result := AppendOnes(result, lng);
				break;
			end;
			if lng = 1 then begin
				result := AppendOnes(result, wdth);
				break;
			end;
		end;
	end;
	result := Trim(result);
end;

end.
