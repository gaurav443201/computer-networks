import java.net.InetAddress;
import java.util.Scanner;

public class DNSLookup {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter IP Address or URL/Hostname: ");
        String input = sc.nextLine();
        try {
            InetAddress address = InetAddress.getByName(input);
            System.out.println("\n----- DNS Details -----");
            System.out.println("Host Name   : " + address.getHostName());
            System.out.println("IP Address  : " + address.getHostAddress());
        } catch (Exception e) {
            System.out.println("Unable to perform DNS lookup.");
            System.out.println("Error: " + e.getMessage());
        }
        sc.close();
    } 
}
