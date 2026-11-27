public class Accumulation {
    public static int[] accumulate(int[] nums) {
        int[] acc = new int[nums.length];
        acc[0] = nums[0];
        for (int i = 1; i < nums.length; i++) {
            acc[i] = acc[i - 1] + nums[i];
        }
        return acc;
    }

    public static int sum(int[] acc, int i, int j) {
        if (i == 0) return acc[j];
        else return acc[j] - acc[i - 1];
    }

    public static void main(String[] args) {
        int[] nums = {-2, -3, 4, -1, -2, 1, 5, -3};
        int[] acc = accumulate(nums);

        System.out.println("Accumulated List:");
        for (int n : acc) {
            System.out.print(n + " ");
        }

        // Example usage
        System.out.println("\nSum(2, 5): " + sum(acc, 2, 5)); // 4 + (-1) + (-2) + 1 = 2
    }
}
