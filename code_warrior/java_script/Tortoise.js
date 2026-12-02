function secs_to_hms(s0)
		{
		let h = 0;
		let m = 0;
		let s = s0;
		if (s > 59)
			{
			m = Math.trunc(s / 60);
			s = s % 60;
			}
		if (m > 59)
			{
			h = Math.trunc(m / 60);
			m = m % 60;
			}
		return [h, m, s];
		}

function race(v1, v2, g) {
		if (v1 >= v2)
			return null;
		let s = parseInt(3600.0  * g / (v2 - v1));
		return secs_to_hms(s);
}
