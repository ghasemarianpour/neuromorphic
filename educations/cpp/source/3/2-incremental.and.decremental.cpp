#include <iostream>
using namespace std;
int main()
{
	int m, n;
	m = 75;
	n = ++m;
	cout << "m = " << m << ", n = " << n << endl;
	m = 75;
	n = m++;
	cout << "m = " << m << ", n = " << n;
	return 0;
}