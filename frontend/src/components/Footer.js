import '../styles/Footer.css';
import { Link } from 'react-router-dom';
import { FaPhone, FaEnvelope, FaMapMarkerAlt } from 'react-icons/fa';


const Footer = () => {
  return (
    <footer className="modern-footer">
      <div className="footer-main">
        <div className="footer-brand">
          <h4>KelzNet Tech Solutions</h4>
          <p>Professional IT Solutions</p>
        </div>
        
        <div className="footer-links">
          <div className="link-group">
            <span>Quick Links</span>
            <div className="nav-tags">
              <Link to="/" className="nav-tag">Home</Link>
              <Link to="/services" className="nav-tag">Services</Link>
              <Link to="/about" className="nav-tag">About</Link>
              <Link to="/contact" className="nav-tag">Contact Us</Link>
              <Link to="/bookingForm" className="nav-tag">Book Service</Link>
              <Link to="/testimonial" className="nav-tag">Testimonials</Link>
            </div>
          </div>

          <div className="link-group">
            <span>Services</span>
            <div className="service-tags">
              <span className="tag">Computer Repair</span>
              <span className="tag">Network Setup</span>
              <span className="tag">Software Installation</span>
              <span className="tag">ICT Training</span>
            </div>
          </div>
          
          <div className="link-group">
            <span>Contact</span>
            <div className="contact-info">
              <a href="tel:+256771026689">
                <FaPhone /> +256 771 026689
              </a>
              <a href="mailto:zzlwa4728@gmail.com">
                <FaEnvelope /> zzlwa4728@gmail.com
              </a>
              <span>
                <FaMapMarkerAlt /> Kampala, Uganda
              </span>
            </div>
          </div>
        </div>
      </div>
      
      <div className="footer-bottom">
        <span>&copy; 2025 KelzNet Tech Solutions. All rights reserved.</span>
      </div>
    </footer>
  );
};

export default Footer;
