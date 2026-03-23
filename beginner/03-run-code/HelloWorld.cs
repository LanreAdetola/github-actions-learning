using System;

// A minimal C# console application compiled and run inside GitHub Actions.
class HelloWorld
{
    static void Main(string[] args)
    {
        Console.WriteLine("Hello from C#! 🟣");
        Console.WriteLine("C# is running inside the GitHub Actions runner.");

        int[] numbers = { 1, 2, 3, 4, 5 };
        int sum = 0;
        foreach (int n in numbers) sum += n;
        Console.WriteLine($"Quick maths check: sum = {sum}");
    }
}
