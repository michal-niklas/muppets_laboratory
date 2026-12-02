unit Palindromes;

interface

function PalindromeChainLength(n : integer): integer;

implementation

uses
  SysUtils, StrUtils;

function isPalindrome(s : AnsiString): boolean;
var
	sl, i: integer;
begin
	result := true;
	sl := Length(s);
	for i := 1 to sl div 2 do
		if (s[i] <> s[sl - i + 1]) then begin
			result := false;
			exit;
		end;
end;



function isNumPalindrome(n : integer): boolean;
begin
	result := isPalindrome(IntToStr(n));
end;


function reverseNum(n: integer): integer;
begin
	result := StrToInt(ReverseString(IntToStr(n)));
end;


function PalindromeChainLength(n : integer): integer;
begin
	result := 0;
	while (true) do begin
		if (isNumPalindrome(n)) then
			exit;
		inc(result);
		inc(n, reverseNum(n));
	end;
end;

end.
