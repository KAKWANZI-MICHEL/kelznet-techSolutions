// import '../styles/Footer.css';
// import { FaBeer } from "react-icons/fa";

// const Footer = () => {
//   return (
//     <footer className="modern-footer">
//       <div className="footer-main">
//         <div className="footer-brand">
//           <h4>KelzNet Tech Solutions</h4>
//           <p>Professional IT Solutions</p>
//         </div>
        
//         <div className="footer-links">
//           <div className="link-group">
//             <span>Services</span>
//             <div className="service-tags">
//               <span className="tag">Computer Repair</span>
//               <span className="tag">Network Setup</span>
//               <span className="tag">Software Installation</span>
//               <span className="tag">ICT Training</span>
//             </div>
//           </div>
          
//           <div className="link-group">
//             <span>Contact</span>
//             <div className="contact-info">
//               <a href="tel:+256771026689">📞 +256 771 026689</a>
//               <a href="mailto:zzlwa4728@gmail.com">✉️ zzlwa4728@gmail.com</a>
//               <span>📍 Kampala, Uganda</span>
//             </div>
//           </div>
//         </div>
//       </div>
      
//       <div className="footer-bottom">
//         <span>&copy; 2025 KelzNet Tech Solutions. All rights reserved.</span>
//       </div>
//     </footer>
//   );
// };

// export default Footer;


// import '../styles/Footer.css'; // Import the CSS styles for the footer
// import { FaPhone, FaEnvelope, FaMapMarkerAlt, FaTools, FaNetworkWired, FaLaptopCode, FaChalkboardTeacher } from "react-icons/fa"; // Import icons from react-icons

// // Define the services with their corresponding icons and labels
// const services = [
//   { icon: <FaTools />, label: "Computer Repair" },
//   { icon: <FaNetworkWired />, label: "Network Setup" },
//   { icon: <FaLaptopCode />, label: "Software Installation" },
//   { icon: <FaChalkboardTeacher />, label: "ICT Training" }
// ];

// // Define the contact information with their corresponding icons and values
// const contacts = [
//   { icon: <FaPhone />, value: "+256 771 026689", link: "tel:+256771026689" },
//   { icon: <FaEnvelope />, value: "zziwa4728@gmail.com", link: "mailto:zziwa4728@gmail.com" },
//   { icon: <FaMapMarkerAlt />, value: "Kampala, Uganda" }
// ];

// const Footer = () => {
//   // Footer component definition
//   return (
//     <footer className="modern-footer"> {/* Main footer container */}
//       <div className="footer-main"> {/* Main content area of the footer */}
//         <div className="footer-brand"> {/* Branding section */}
//           <h4>KelzNet Tech Solutions</h4> {/* Company name */}
//           <p>Professional IT Solutions</p> {/* Company tagline */}
//         </div>
        
//         <div className="footer-links"> {/* Links section */}
//           <div className="link-group"> {/* Services group */}
//             <span>Services</span> {/* Services title */}
//             <div className="service-tags"> {/* Container for service tags */}
//               {services.map((service, idx) => ( // Dynamically render each service
//                 <span className="tag" key={idx}>
//                   {service.icon} {/* Service icon */}
//                   {" "}{service.label} {/* Service label */}
//                 </span>
//               ))}
//             </div>
//           </div>
          
//           <div className="link-group"> {/* Contact group */}
//             <span>Contact</span> {/* Contact title */}
//             <div className="contact-info"> {/* Container for contact info */}
//               {contacts.map((contact, idx) => (
//                 contact.link ? ( // If contact has a link, render as anchor
//                   <a href={contact.link} key={idx}>
//                     {contact.icon} {/* Contact icon */}
//                     {" "}{contact.value} {/* Contact value */}
//                   </a>
//                 ) : ( // Otherwise, render as span
//                   <span key={idx}>
//                     {contact.icon} {/* Contact icon */}
//                     {" "}{contact.value} {/* Contact value */}
//                   </span>
//                 )
//               ))}
//             </div>
//           </div>
//         </div>
//       </div>
      
//       <div className="footer-bottom"> {/* Bottom section of the footer */}
//         <span>&copy; 2025 KelzNet Tech Solutions. All rights reserved.</span> {/* Copyright */}
//       </div>
//     </footer>
//   );
// };

// export default Footer; // Export the




import '../styles/Footer.css'; // Import the CSS styles for the footer
import { 
  FaPhone, 
  FaEnvelope, 
  FaMapMarkerAlt, 
  FaTools, 
  FaNetworkWired, 
  FaLaptopCode, 
  FaChalkboardTeacher,
  FaHome,
  FaInfoCircle,
  FaServicestack,
  FaAddressBook,
  FaBook,
  FaQuoteRight
} from "react-icons/fa"; // Import icons from react-icons

// Define the services with their corresponding icons and labels
const services = [
  { icon: <FaTools />, label: "Computer Repair" },
  { icon: <FaNetworkWired />, label: "Network Setup" },
  { icon: <FaLaptopCode />, label: "Software Installation" },
  { icon: <FaChalkboardTeacher />, label: "ICT Training" }
];

// Define the contact information with their corresponding icons and values
const contacts = [
  { icon: <FaPhone />, value: "+256 771 026689", link: "tel:+256771026689" },
  { icon: <FaEnvelope />, value: "zziwa4728@gmail.com", link: "mailto:zzlwa4728@gmail.com" },
  { icon: <FaMapMarkerAlt />, value: "Kampala, Uganda" }
];

// Define the navigation links for the footer and navbar
const navLinks = [
  { icon: <FaHome />, label: "Home", path: "/" },
  { icon: <FaInfoCircle />, label: "About", path: "/about" },
  { icon: <FaServicestack />, label: "Services", path: "/services" },
  { icon: <FaAddressBook />, label: "Contact Us", path: "/contact" },
  { icon: <FaBook />, label: "Booking Form", path: "/booking" },
  { icon: <FaQuoteRight />, label: "Testimonials", path: "/testimonials" }
];

const Footer = () => {
  // Footer component definition
  return (
    <footer className="modern-footer"> {/* Main footer container */}
      <div className="footer-main"> {/* Main content area of the footer */}
        <div className="footer-brand"> {/* Branding section */}
          <h4>KelzNet Tech Solutions</h4> {/* Company name */}
          <p>Professional IT Solutions</p> {/* Company tagline */}
        </div>
        
        <div className="footer-links"> {/* Links section */}
          <div className="link-group"> {/* Navigation group */}
            <span>Pages</span> {/* Pages title */}
            <div className="nav-links"> {/* Container for navigation links */}
              {navLinks.map((nav, idx) => (
                <a href={nav.path} className="nav-link" key={idx}>
                  {nav.icon} {/* Navigation icon */}
                  {" "}{nav.label} {/* Navigation label */}
                </a>
              ))}
            </div>
          </div>

          <div className="link-group"> {/* Services group */}
            <span>Services</span> {/* Services title */}
            <div className="service-tags"> {/* Container for service tags */}
              {services.map((service, idx) => ( // Dynamically render each service
                <span className="tag" key={idx}>
                  {service.icon} {/* Service icon */}
                  {" "}{service.label} {/* Service label */}
                </span>
              ))}
            </div>
          </div>
          
          <div className="link-group"> {/* Contact group */}
            <span>Contact</span> {/* Contact title */}
            <div className="contact-info"> {/* Container for contact info */}
              {contacts.map((contact, idx) => (
                contact.link ? ( // If contact has a link, render as anchor
                  <a href={contact.link} key={idx}>
                    {contact.icon} {/* Contact icon */}
                    {" "}{contact.value} {/* Contact value */}
                  </a>
                ) : ( // Otherwise, render as span
                  <span key={idx}>
                    {contact.icon} {/* Contact icon */}
                    {" "}{contact.value} {/* Contact value */}
                  </span>
                )
              ))}
            </div>
          </div>
        </div>
      </div>
      
      <div className="footer-bottom"> {/* Bottom section of the footer */}
        <span>&copy; 2025 KelzNet Tech Solutions. All rights reserved.</span> {/* Copyright */}
      </div>
    </footer>
  );
};

export default Footer; // Export the Footer component